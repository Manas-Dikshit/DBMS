# Practice Problems — Functional Dependencies

## Problem 1: Attribute closure
**Given:** Relation `R(A,B,C,D,E)`, FDs `F = {A→B, B→C, C→D}`. Find `A^+`.

**Solution:**
1. Start: `A^+ = {A}`.
2. `A→B` applies (A in closure): add B → `A^+ = {A,B}`.
3. `B→C` applies: add C → `A^+ = {A,B,C}`.
4. `C→D` applies: add D → `A^+ = {A,B,C,D}`.
5. No more changes. **Result:** `A^+ = {A,B,C,D}`.

**Verification:** No other FD gives E, so correct.

---

## Problem 2: Candidate key
**Given:** `R(A,B,C,D)`, `F = {A→B, B→C, C→D}`. Find candidate keys.

**Solution:**
- `A^+ = {A,B,C,D} = all attributes` → A is a candidate key.
- Check subsets of A: none. Check others: `B^+={B,C,D}` no, `C^+={C,D}` no, `D^+={D}` no.
- **Candidate key:** `{A}`.

---

## Problem 3: Minimal cover
**Given:** `F = {A→BC, B→C, A→B, AB→C}`. Find minimal cover.

**Solution:**
1. **RHS to single:** `{A→B, A→C, B→C, A→B, AB→C} → {A→B, A→C, B→C, AB→C}`.
2. **LHS reduction on AB→C:** `A^+` under `{A→B,A→C,B→C}` = `{A,B,C}` contains C, so B is extraneous → replace with `A→C`. Set: `{A→B,A→C,B→C,A→C} → {A→B,A→C,B→C}`.
3. **Redundancy:** `A→C` implied by `A→B,B→C`? `A^+` without `A→C` gives `{A,B,C}` includes C → redundant. Remove → `{A→B,B→C}`.
4. Verify `A→B,B→C` not removable. **Minimal cover:** `{A→B, B→C}`.
