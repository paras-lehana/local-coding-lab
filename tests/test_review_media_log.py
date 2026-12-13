"""Use both native media log styles and reject incomplete decode evidence."""

import unittest

from scripts import review_media_log


BATCHED = """0.19.555.238 I slot encode_mtmd_: id  0 | task 0 | encoding mtmd batch from idx = 68, n_chunks = 1
1.35.172.202 I decoding image batch 1/2, n_tokens_batch = 16
1.38.330.001 I image decoded (batch 1/2) in 3158 ms
1.38.331.689 I decoding image batch 2/2, n_tokens_batch = 13
1.41.271.893 I image decoded (batch 2/2) in 2938 ms"""


class ReviewMediaLogTests(unittest.TestCase):
    def test_batched_image_and_omission_control(self):
        photo = review_media_log.review(BATCHED, modality="image", media_supplied=True)
        self.assertTrue(photo["media_matches_packet"])
        self.assertEqual(photo["decoded_media_tokens"], 29)
        self.assertEqual(photo["decoded_media_batches"], 2)
        self.assertEqual(photo["completed_media_chunks"], 1)
        self.assertEqual(photo["request_encoder_trace_lines"], 1)
        self.assertFalse(review_media_log.review(
            BATCHED, modality="image", media_supplied=False)["media_matches_packet"])

    def test_legacy_audio_with_two_chunks(self):
        one = ("I encoding audio slice...\nI decoding audio batch 1/1, n_tokens_batch = 3"
               "\nI audio decoded (batch 1/1) in 1 ms")
        result = review_media_log.review(one + "\n" + one, modality="audio", media_supplied=True)
        self.assertTrue(result["media_matches_packet"])
        self.assertEqual(result["completed_media_chunks"], 2)
        self.assertEqual(result["decoded_media_tokens"], 6)

    def test_no_trace_but_successful_embedding_decodes(self):
        log = "\n".join(BATCHED.splitlines()[1:])
        result = review_media_log.review(log, modality="image", media_supplied=True)
        self.assertTrue(result["media_matches_packet"])
        self.assertEqual(result["request_encoder_trace_lines"], 0)

    def test_failed_incomplete_and_mixed_batches(self):
        controls = (BATCHED.rsplit("\n", 1)[0], "\n".join(BATCHED.splitlines()[:3]),
                    BATCHED.replace("image decoded (batch 2/2)", "image decoded (batch 1/2)"),
                    BATCHED.replace("image batch 2/2", "audio batch 2/2"))
        for log in controls:
            with self.subTest(log=log):
                self.assertFalse(review_media_log.review(
                    log, modality="image", media_supplied=True)["media_matches_packet"])
                self.assertFalse(review_media_log.review(
                    log, modality="image", media_supplied=False)["media_matches_packet"])

    def test_omission_ignores_warmup_and_quoted_logs(self):
        log = ('0.00.100.206 I get_dummy_batch: warmup with image size = 896 x 896\n'
               '0.01.000.012 D prompt: "I decoding image batch 1/1, n_tokens_batch = 42"')
        self.assertTrue(review_media_log.review(
            log, modality="image", media_supplied=False)["media_matches_packet"])
        self.assertFalse(review_media_log.review(
            log, modality="image", media_supplied=True)["media_matches_packet"])
        self.assertFalse(review_media_log.review(
            "", modality="image", media_supplied=False)["media_matches_packet"])
