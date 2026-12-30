# Fundamentals of Astrodynamics 5: Orbit perturbations

Chapters 20–23 and appendices. About 30 words per topic; section numbers refer to Wakker (2015).

## 1. Perturbing forces and the perturbed two-body problem (§20, §21.1)
Real orbits deviate from Keplerian motion because of Earth's non-spherical gravity, drag, Moon/Sun and planetary attraction, radiation pressure and electromagnetic forces. Perturbation analysis writes the acceleration as central gravity plus small perturbing terms.

## 2. Earth's gravitational field and spherical harmonics (§20.1, §23)
Earth's oblate, lumpy mass makes its potential differ from a point mass. Spherical harmonic coefficients—zonal (J2, J3…), tesseral (C22, S22…) and sectorial—describe it. J2 dominates; EGM/GRACE/GOCE models provide coefficients.

## 3. Atmospheric drag (§20.2)
Drag acceleration is opposite velocity, proportional to density, drag coefficient, area-to-mass ratio and v². Density varies with solar activity, altitude and latitude; drag lowers semi-major axis and eccentricity, causing orbit decay and re-entry.

## 4. Gravitational attraction by other celestial bodies (§20.3)
The Moon, Sun and planets exert third-body tidal accelerations. Their effect is small near Earth but drives long-period and secular variations for high orbits, and is essential for lunar and interplanetary design.

## 5. Radiation forces (§20.4)
Solar radiation pressure acceleration depends on solar flux, cross-sectional area, reflectivity, mass and shadow (penumbra/umbra). It perturbs high area-to-mass satellites and geostationary orbits; solar activity and eclipse seasons modulate the effect.

## 6. Electromagnetic forces (§20.5)
A charged spacecraft moving through Earth's magnetic field experiences Lorentz forces and torques. Charging from plasma and photoelectrons is usually small but matters for tethers, electrodynamic propulsion and precise drag-free missions.

## 7. Special and general perturbation methods (§20.6–20.7)
Special perturbations integrate the perturbed equations numerically: Cowell's method sums accelerations, Encke's method integrates deviations; variation of parameters updates orbital elements. General perturbations use analytic averaging and series (Lagrange, Gauss, Kaula).

## 8. Basic equations and osculating elements (§21.1)
Perturbation equations use osculating orbital elements that fit the instantaneous state vector to a Kepler orbit. Short-period, long-period and secular variations categorize effects; averaging separates them.

## 9. Effects of the J2 zonal harmonic (§21.2, §23.2–23.3)
J2 causes secular nodal regression (Ω̇), apsidal precession (ω̇) and mean-motion correction, plus short-period variations. Critical inclination 63.435° makes ω̇ vanish; J2 also drives sun-synchronous nodal rates and repeat ground tracks.

## 10. Lunisolar, drag, radiation and tesseral perturbations (§21.3–21.7)
Lunar and solar gravity produce long-period variations and resonances for high orbits; drag decays a and e; radiation pressure mainly changes e; electromagnetic forces affect charged objects; J22 (C22, S22) produces longitude-dependent geopotential resonance.

## 11. Lagrange's and Gauss' planetary equations (§22.1–22.5)
Lagrange's planetary equations give element rates from perturbing potential via Delaunay variables; canonical form and singularities at e = 0 or i = 0 need care. Gauss' form uses radial, transverse, normal accelerations.

## 12. Applying Gauss' equations to maneuvers (§22.6–22.7)
Gauss' equations relate impulsive Δv components to changes in a, e, i, Ω and ω, showing which burn direction is efficient for each element change. Approximate analytical solutions help design low-thrust and finite-burn maneuvers.

## 13. Periodic variations, Kaula theory and averaging (§23.4–23.6)
Kaula's theory expands the gravity potential in spherical harmonics with inclination and eccentricity functions. Averaging separates secular, long-period and short-period terms; osculating, mean and mean-mean elements describe the filtered, long-term orbit.

## 14. Specialized orbits (§23.7)
Mission designs exploit perturbations: sun-synchronous orbits (precessing with the Sun), frozen orbits (stable eccentricity/argument of perigee near critical inclination), repeat-ground-track orbits, GPS constellation resonances, Molniya and Tundra orbits, oceanography orbits.

## 15. Constants, formulas and further reading (Appendices A–C)
Appendix A lists recommended astrodynamics texts; Appendix B gives astronomical and geophysical constants and parameters; Appendix C compiles formulas for elliptical, parabolic and hyperbolic orbits. Useful quick-reference material.
