// Post-review diagnostics for the original plain-JSON deepMerge contract.
function checkMergeReapplication(test, eq, merge) {
  test("successive settings overlays", () => {
    const defaults = { editor: { tabSize: 2, wrap: true, languages: ["js", "ts"] }, profile: "default" };
    const workspace = { editor: { tabSize: 4, languages: ["js"] }, profile: "workspace" };
    const first = merge(defaults, workspace);
    const result = merge(first, { editor: { wrap: false, languages: ["python"] } });
    eq(result, { editor: { tabSize: 4, wrap: false, languages: ["python"] }, profile: "workspace" });
    eq(first, { editor: { tabSize: 4, wrap: true, languages: ["js"] }, profile: "workspace" });
    eq(defaults, { editor: { tabSize: 2, wrap: true, languages: ["js", "ts"] }, profile: "default" });
  });

  test("reapplying an overlay yields a fresh result", () => {
    const defaults = { theme: { name: "light", shortcuts: [{ key: "P" }] } };
    const patch = { theme: { name: "dark" } };
    const first = merge(defaults, patch);
    const second = merge(first, patch);
    eq(first, { theme: { name: "dark", shortcuts: [{ key: "P" }] } });
    eq(second, first);
    first.theme.shortcuts[0].key = "R";
    eq(second.theme.shortcuts, [{ key: "P" }]);
    eq(defaults.theme.shortcuts, [{ key: "P" }]);
  });

  test("independent consumers of nested defaults and patches", () => {
    const defaults = { groups: [[{ label: "local" }]], client: { retries: 1 } };
    const patch = { client: { paths: [[{ name: "src" }]] } };
    const left = merge(defaults, patch);
    const right = merge(defaults, patch);
    left.groups[0][0].label = "changed";
    right.client.paths[0][0].name = "changed";
    eq(defaults.groups, [[{ label: "local" }]]);
    eq(patch.client.paths, [[{ name: "src" }]]);
    eq(right.groups, [[{ label: "local" }]]);
    eq(left.client.paths, [[{ name: "src" }]]);
  });

  test("falsy scalars are explicit replacements", () => {
    const defaults = { options: { count: 15, enabled: true, profile: "alpha", remote: { url: "value" } } };
    const result = merge(defaults, { options: { count: 0, enabled: false, profile: "", remote: null } });
    eq(result, { options: { count: 0, enabled: false, profile: "", remote: null } });
    const next = merge(result, { options: { remote: { url: "new" }, enabled: true } });
    eq(next, { options: { count: 0, enabled: true, profile: "", remote: { url: "new" } } });
    eq(result.options.remote, null);
  });

  test("Unicode settings keys keep distinct spellings", () => {
    const defaults = { lang: { "\u00e9": { keep: 1 }, "e\u0301": { keep: 2 } } };
    const result = merge(defaults, { lang: { "e\u0301": { added: 5 }, "\u65e5": { added: 6 } } });
    eq(result, { lang: { "\u00e9": { keep: 1 }, "e\u0301": { keep: 2, added: 5 }, "\u65e5": { added: 6 } } });
    eq(defaults, { lang: { "\u00e9": { keep: 1 }, "e\u0301": { keep: 2 } } });
  });

  test("deep settings with a wide unchanged branch", () => {
    const depth = 80;
    const wrap = (leaf) => {
      for (let index = 0; index < depth; index++) leaf = { nested: leaf };
      return leaf;
    };
    const unwrap = (root) => {
      for (let index = 0; index < depth; index++) root = root.nested;
      return root;
    };
    const wide = Object.fromEntries(Array.from({ length: 128 }, (_, index) => ["field" + index, { value: index }]));
    const defaults = { branch: wrap({ keep: true, flags: ["a", "b"] }), overrides: wide };
    const patch = { branch: wrap({ flags: ["c"] }), overrides: { field63: { edited: true } } };
    const result = merge(defaults, patch);
    eq(unwrap(result.branch), { keep: true, flags: ["c"] });
    eq(Object.keys(result.overrides).length, 128);
    eq(result.overrides.field63, { value: 63, edited: true });
    result.overrides.field127.value = -1;
    eq(defaults.overrides.field127, { value: 127 });
    eq(unwrap(defaults.branch), { keep: true, flags: ["a", "b"] });
  });
}
