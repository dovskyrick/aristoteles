# Fundamentals of Astrodynamics 1: Foundations and the three-body problem

Chapters 1–4. About 30 words per topic; section numbers refer to Wakker (2015).

## 1. Newton's three laws of motion (§1.1)
Three axioms from the *Principia* (1687): inertia, force equals rate of change of momentum (F = dp/dt), and action equals reaction. They define force, mass and inertial motion for astrodynamics.

## 2. Inertial and pseudo-inertial reference frames (§1.2, §2.6)
Inertial frames are non-accelerating, non-rotating references where Newton's laws hold. Pseudo-inertial frames are accelerating frames such as Earth-centered or barycentric ones, handled by adding small correction terms.

## 3. Deterministic and chaotic motion (§1.3)
Newtonian mechanics is deterministic: initial conditions fix the future. Chaotic systems amplify tiny errors exponentially (Lyapunov instability), limiting long-term prediction despite exact equations. Gravitational n-body systems can be chaotic.

## 4. Newton's law of gravitation (§1.4)
Every mass attracts every other with force proportional to both masses and inversely proportional to distance squared: F = G m1 m2 / r², directed along the line joining them.

## 5. Gravity of a spherical shell and sphere (§1.5)
A uniform spherical shell attracts an external point as if all its mass were at the center; inside, its gravitational pull is zero. A solid sphere is the sum of such shells.

## 6. External gravity field of an arbitrary body (§1.6)
Non-spherical bodies have an external potential expanded in spherical harmonics: zonal (latitude only), tesseral (longitude and latitude) and sectorial (longitude only) terms, such as J2, C22, S22. Coefficients define models like EGM.

## 7. Rocket thrust maneuvers (§1.7)
Rockets accelerate by ejecting mass. The Tsiolkovsky rocket equation gives Δv = Isp g0 ln(m0/mf), with specific impulse Isp; thrust is F = ṁ Ve. Propellant mass grows exponentially with required Δv.

## 8. Astronomy and the solar system (§1.8)
Overview of the Sun, planets, moons, asteroids and comets, and the vast distance and mass scales. Spacecraft motion is usually dominated by one body, justifying two-body approximations.

## 9. Many-body problem and integrals of motion (§2.1, §2.3)
For n gravitating bodies, total linear momentum, angular momentum and energy are conserved. The center of mass moves uniformly; relative motion reduces to n−1 bodies. Polar moment of inertia links energy and angular momentum.

## 10. Barycenter, evolution and total collision (§2.2, §2.4–2.5)
Each body orbits the common barycenter. n-body systems exchange energy; close encounters eject bodies or produce collapses. Total collision is a singular event; hierarchical systems with separated scales tend to be stable.

## 11. Three-body equations and central configurations (§3.1–3.2)
The general three-body problem has no closed-form solution (Poincaré). Central configurations give rigidly rotating relative equilibria: collinear Euler solutions and equilateral Lagrange solutions, the latter stable only for small mass ratios.

## 12. Circular restricted three-body problem and Jacobi integral (§3.3–3.5)
Two massive bodies move in circles; a massless third body moves in their rotating frame. The Jacobi constant bounds allowed motion through zero-velocity surfaces. The Copenhagen problem is the equal-mass case (μ = 0.5).

## 13. Libration points, Hill surfaces and stability (§3.6–3.9)
Five equilibrium points: three collinear (L1, L2, L3), unstable; two triangular (L4, L5), stable for μ < 0.0385. Hill's zero-velocity surfaces pinch at L1, opening necks between regions. Jupiter's Trojans librate around L4/L5.

## 14. Motion about the libration points (§3.10)
Linearized motion separates in-plane and out-of-plane oscillations. Families include Lissajous and halo orbits around collinear points, plus quasi-periodic and periodic orbits, used for communication relays and astronomy missions near libration points.

## 15. Low-energy transfers and the sphere of influence (§3.11–3.13, §4)
Modern lunar and planetary transfers use chaotic three-body dynamics: ballistic capture (Belbruno), weak stability boundary (WSB), invariant manifolds of halo/Lissajous orbits, and resonant transitions. Sphere of influence and patched conics simplify many-body relative motion.
