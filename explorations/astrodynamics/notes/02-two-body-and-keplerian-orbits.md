# Fundamentals of Astrodynamics 2: Two-body problem and Keplerian orbits

Chapters 5–10. About 30 words per topic; section numbers refer to Wakker (2015).

## 1. Conservation laws of the two-body problem (§5.1)
The two-body problem conserves specific angular momentum h = r × v, fixing the orbital plane, and specific energy ε = v²/2 − μ/r. Both follow from the central inverse-square force.

## 2. Shape of the orbit and conic sections (§5.2–5.3)
Orbits are conics with the central body at a focus: circle, ellipse, parabola or hyperbola. Eccentricity e and semilatus rectum p set the shape; the sign of total energy decides the conic type.

## 3. Kepler's laws and the road to heliocentrism (§5.4–5.5)
Kepler: orbits are ellipses, equal areas in equal times, and period squared proportional to semi-major axis cubed. Copernicus, Tycho Brahe, Galileo and Newton replaced geocentrism with heliocentrism and universal gravitation.

## 4. Velocity components and the vis-viva equation (§5.6)
Velocity splits into radial and transverse components; flight path angle γ is measured from local horizontal. Vis-viva gives v² = μ(2/r − 1/a). These supply speed and direction anywhere on an orbit.

## 5. Eccentricity vector and stability of Kepler orbits (§5.7–5.8)
The eccentricity (Laplace–Runge–Lenz) vector points toward periapsis and has magnitude e. It stays constant under pure inverse-square gravity, proving orbits are closed conics; its drift measures perturbations. Stability concerns boundedness under small changes.

## 6. Roche limit (§5.9)
A satellite held together only by self-gravity breaks up inside the Roche limit, where the primary's tidal forces exceed its own gravity. This explains planetary rings and the fragmentation of comets.

## 7. Relativistic effects (§5.10)
Newtonian gravity is an approximation. General relativity adds perihelion precession (Mercury: 43″ per century), light bending, gravitational redshift and frame dragging—small for spacecraft but relevant for precise timing and navigation.

## 8. Solar radiation pressure and the Poynting–Robertson effect (§5.11)
Photons carry momentum, pushing spacecraft and dust with a force proportional to 1/r² and area-to-mass ratio. Poynting–Robertson drag makes dust spiral inward toward the Sun; radiation pressure dominates small particles.

## 9. Elliptical and circular orbits (§6.1–6.4)
For an ellipse, ε = −μ/(2a); circular speed is v = √(μ/r) and period T = 2π√(a³/μ), proving Kepler's third law. Energy and angular momentum fix apogee/perigee distances and speeds.

## 10. Kepler's equation and anomalies (§6.5–6.6)
Mean anomaly M = E − e sin E relates time to eccentric anomaly E; true anomaly ν gives position. Solve Kepler's equation by Newton iteration or series. Convergence slows as e approaches 1.

## 11. Lambert's theorem and Lambert's problem (§6.7)
Lambert's theorem: transfer time between two positions depends only on semi-major axis, chord and sum of radii, not orbit shape. Lambert's problem reconstructs an orbit from two position vectors and a time of flight.

## 12. Parabolic orbits (§7)
A parabola has ε = 0, e = 1 and vesc = √(2μ/r). Barker's equation gives time of flight; Euler's equation is the parabolic analogue of Lambert's theorem relating two positions and time.

## 13. Hyperbolic orbits (§8)
Hyperbolas have ε > 0, e > 1 and excess speed v∞ = √(2ε). Hyperbolic anomaly H relates position to time; impact parameter and turning angle describe flybys; asymptotes set arrival/departure directions.

## 14. Relative motion of two satellites: Clohessy–Wiltshire (§9)
The Clohessy–Wiltshire (CW, Hill) equations linearize relative motion near a circular reference orbit. Solutions show drifting, oscillating and bounded relative orbits; impulsive Δv produces V-bar and R-bar hops for rendezvous.

## 15. Regularization (§10)
Kepler's equations become singular at r = 0 and numerically stiff for e → 1 or close approaches. Burdet and Stiefel regularization with a generalized time transformation removes the singularity and stabilizes numerical integration.
