# Formalism And Algorithm Guidelines

Use this reference for formalism, Supplemental Material derivations, update ratios, branch conventions, numerical stabilization, and benchmark reproducibility details.
The manuscript-wide story, evidence, and reader-clarity principles
in `manuscript-story-evidence-principles.md` also inform the technical guidance
below.

## Main Text

- Keep main-text theorems to 1--2 direct physical sentences. Attach each hypothesis to the exact object it constrains (e.g., $g_\gamma>0$ on $\hat H$ rather than on the HS-decoupled slices) and state the complete physical conclusion explicitly (e.g., real and strictly positive weights, hence sign-problem-free). Place routine setup before the theorem, proof-only parameters (such as scaling paths) inside the proof, and edge-case mathematical qualifiers (such as trace-class or non-scalar caveats) in the SM.
- Prefer familiar physics derivations in the main text (e.g., energy-eigenbasis bounds rather than operator-norm or trace-norm shorthand, and "is finite" rather than "converges absolutely"), while keeping the full functional-analytic argument in the SM.
- Do not spoil conclusions or proof mechanisms in a section or paragraph opening before stating the theorem and walking through the steps. Open sections with the motivating physical question, begin derivations directly with the concrete first step (sufficiency first, necessity concisely, SM pointer at the end), and strip negative asides that imply hidden prior-draft context (such as "without requiring Kramers degeneracy" or "when no decoupled sectors exist").
- Display visually dense identities (such as HS integral transformations) on their own line rather than cramping them inline in a narrow PRL column, and avoid intermediate operators or duplicate indices when a direct expression suffices.
- Protect narrative center of gravity and rhythm: keep method well-definedness prerequisites inside the formalism section rather than diluting the main result section, and place secondary consequences (such as determinant-pole or infinite-variance avoidance) in `Concluding remarks` rather than interrupting derivations.
- Connect the formulas to the AFQMC construction: HS fields decouple interactions into one-body problems, and the Monte Carlo samples spacetime auxiliary-field configurations.
- Introduce notation only when it carries a result. Prefer direct trace and determinant formulas over notation-only displays.
- Use displayed equations for core formulas and results. Put local definitions, matrix conventions, and one-use objects inline when readability allows.
- Explain what physical or algorithmic question each formula answers and how it follows from the preceding steps. Introduce representation matrices using familiar physics notation on first appearance (e.g., $\Theta=U\mc K$ with unitary $U$ and complex conjugation $\mc K$), explicitly connect intermediate algebraic factors back to the target formula, let clean proofs conclude directly without defensive sign-independence remarks (such as "none of these steps depends on the sign of..."), and avoid vague verbal stand-ins (such as "the scalar exponential") where the displayed formula speaks for itself. Place the physical interpretation where it best helps understanding.
- Avoid compact prose that transfers work to the reader: unexplained forward references, abrupt technical openings, dense semicolon chains, or comparisons that do not state the concrete differences.
- Keep early formalism independent of later benchmark details unless the object has already been introduced.
- Compare bosonic and fermionic AFQMC weights through concrete formula differences: the matrix structure and whether the determinant is in the numerator or denominator.
- Introduce Nambu language only after a pairing term or particle-number-nonconserving evolution makes it necessary.
- When shortening the main text, preserve the omitted derivation, caveat, or implementation detail in SM if it supports a formula or claim.

## Supplemental Derivations

- Prefer elementary, intuitive routes that serve the physical question. Show the
  algebra needed to follow the result; explain the content and purpose of any
  abstract mathematical tool used.
- Order derivations from simple to general: HS identities, number-conserving trace, Green functions, local updates, then paired/Nambu formulas.
- For every local update, show the matrix factorization, determinant reduction, and Green/resolvent update. Use Sherman-Morrison or Woodbury explicitly when locality is essential.
- Avoid phrases that hide algebra, such as "the same manipulation gives," when the omitted step is needed to check a formula.
- Use intermediate symbols only when they shorten multiple subsequent equations. Do not introduce one-use variables that hide the evaluated matrix.
- State branch conventions as mathematical choices and physical-regime assumptions. Do not present unreported diagnostics or scans as part of the algorithm.

## Algorithm Fidelity

- A Metropolis ratio is a ratio of the full auxiliary-field measure. Include all changing factors: HS Gaussian weights, determinant or square-root determinant factors, and normal-ordering constants when present.
- In sign-free formulas, write the physical ratio as nonnegative. Do not add absolute values, phases, or code-level repairs unless the manuscript explicitly studies them.
- When an algorithmic simplification depends on a symmetry or conjugacy relation, derive it from the slice generator or matrix product before stating the computational consequence.
- Translate implementation details into physics-algorithm prose. Use code names only when they are necessary for reproducibility.

## Stabilization And Reproducibility

- Define the propagated object, the equal-time cut, and the cyclic product before discussing stabilization.
- Explain the propagation window and its cadence as part of the sweep, not as a detached parameter definition.
- State the product orientation and factorization convention before writing a stabilized solve.
- Explain why the stabilized representation is algebraically the same AFQMC product in exact arithmetic.
- If the exact algebra has extra structure but the implementation uses a generic numerical stabilization, keep those claims separate.
- For benchmark reproducibility, include HS fields, initialization, proposal distribution and width, warmup, stabilization cadence, statistics, and reference-solver truncation checks when available.
