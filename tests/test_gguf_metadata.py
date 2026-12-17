"""Verify tokenizer qualification reads without loading model tensors."""
from __future__ import annotations

from hashlib import sha256
from io import BytesIO
from pathlib import Path
import struct
import tempfile
import unittest

from scripts import gguf_metadata


def gguf_string(value: str) -> bytes:
    """Encode exact UTF-8 bytes in the GGUF string wire format."""
    raw = value.encode('utf-8')
    return struct.pack('<Q', len(raw)) + raw


def inert_header() -> bytes:
    """Build a metadata-only file with policy scalars and skipped arrays."""
    fields = [
        ('general.architecture', 8, gguf_string('dhirmoe')),
        ('dhirmoe.context_length', 4, struct.pack('<I', 16384)),
        ('tokenizer.ggml.model', 8, gguf_string('gpt2')),
        ('tokenizer.ggml.bos_token_id', 4, struct.pack('<I', 1)),
        ('tokenizer.ggml.eos_token_id', 4, struct.pack('<I', 2)),
        ('tokenizer.ggml.eot_token_id', 4, struct.pack('<I', 3)),
        ('tokenizer.ggml.add_bos_token', 7, struct.pack('<?', False)),
        ('tokenizer.ggml.tokens', 9,
         struct.pack('<IQ', 8, 2) + gguf_string('नमस्ते') + gguf_string('x')),
        ('tokenizer.ggml.merges', 9,
         struct.pack('<IQ', 8, 1) + gguf_string('a b')),
        ('tokenizer.chat_template', 8, gguf_string('{{ messages }}')),
    ]
    return (b'GGUF' + struct.pack('<IQQ', 3, 0, len(fields))
            + b''.join(gguf_string(key) + struct.pack('<I', kind) + value
                       for key, kind, value in fields))


class TokenizerMetadataTests(unittest.TestCase):
    """Keep old evidence stable while exposing explicit token policy fields."""

    def test_default_still_omits_tokenizer_scalars_and_arrays(self) -> None:
        """Existing collectors receive the original subset without opt-in."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'inert.gguf'
            path.write_bytes(inert_header())
            result = gguf_metadata.inspect(path)
        self.assertEqual(result['general.architecture'], 'dhirmoe')
        self.assertEqual(result['tokenizer.chat_template'], '{{ messages }}')
        self.assertEqual(
            [key for key in result if key.startswith('tokenizer.')],
            ['tokenizer.chat_template'])

    def test_opt_in_preserves_ids_types_and_skips_large_arrays(self) -> None:
        """False is retained as a policy flag, not omitted or coerced to an ID."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'inert.gguf'
            path.write_bytes(inert_header())
            result = gguf_metadata.inspect(
                path, include_tokenizer_scalars=True)
        self.assertEqual(result['tokenizer.ggml.model'], 'gpt2')
        self.assertEqual(result['tokenizer.ggml.bos_token_id'], 1)
        self.assertEqual(result['tokenizer.ggml.eos_token_id'], 2)
        self.assertEqual(result['tokenizer.ggml.eot_token_id'], 3)
        self.assertIs(result['tokenizer.ggml.add_bos_token'], False)
        self.assertNotIn('tokenizer.ggml.tokens', result)
        self.assertNotIn('tokenizer.ggml.merges', result)
        self.assertEqual(result['tensor_count'], 0)

    def test_truncated_scalar_string_is_not_accepted(self) -> None:
        """Optional qualification must retain the parser's truncation check."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'inert.gguf'
            path.write_bytes(inert_header()[:-1])
            with self.assertRaisesRegex(ValueError, 'Truncated GGUF string'):
                gguf_metadata.inspect(path, include_tokenizer_scalars=True)

    def test_fingerprint_covers_array_type_and_exact_token_bytes(self) -> None:
        original = inert_header()
        encoded_tokens = struct.pack('<IIQ', 9, 8, 2) + gguf_string('नमस्ते') + gguf_string('x')
        changed = original.replace(encoded_tokens, encoded_tokens[:-1] + b'y')
        scan = lambda data: gguf_metadata.inspect_stream(
            BytesIO(data), len(data), include_tokenizer_fingerprints=True)
        first = scan(original)['tokenizer_field_sha256']
        last = scan(changed)['tokenizer_field_sha256']
        self.assertEqual(first['tokenizer.ggml.tokens'], sha256(encoded_tokens).hexdigest())
        self.assertEqual({key for key in first if first[key] != last[key]},
                         {'tokenizer.ggml.tokens'})
        self.assertNotIn('tokenizer_field_sha256',
                         gguf_metadata.inspect_stream(BytesIO(original), len(original)))

    def test_fingerprint_respects_supplied_prefix_limit(self) -> None:
        header = inert_header()
        cutoff = header.index(b'tokenizer.ggml.merges') - 1
        with self.assertRaisesRegex(ValueError, 'Metadata field extends'):
            gguf_metadata.inspect_stream(BytesIO(header), cutoff,
                                         include_tokenizer_fingerprints=True)

    def test_bounded_stream_uses_declared_full_size_for_tensor_spans(self) -> None:
        """A range need only contain the header, with a complete directory."""
        base = inert_header()
        header = (base[:8] + struct.pack('<Q', 1) + base[16:]
                  + gguf_string('blk.0.ffn_down_exps.weight')
                  + struct.pack('<I2QIQ', 2, 64, 128, 42, 0))
        data_start = (len(header) + 31) // 32 * 32
        original_size = data_start + 128 * 18
        result = gguf_metadata.inspect_stream(
            BytesIO(header), len(header), original_size)
        self.assertEqual(result['tensor_data_start'], data_start)
        self.assertEqual(result['tensors'][0]['storage_span_bytes'], 128 * 18)
        with self.assertRaisesRegex(ValueError, 'Tensor directory extends'):
            gguf_metadata.inspect_stream(
                BytesIO(header), len(header) - 1, original_size)


if __name__ == '__main__':
    unittest.main()
