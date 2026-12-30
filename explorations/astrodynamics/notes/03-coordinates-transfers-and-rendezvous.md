# Fundamentals of Astrodynamics 3: Coordinates, transfers, phasing and rendezvous

Chapters 11–15. About 30 words per topic; section numbers refer to Wakker (2015).

## 1. Position on Earth and geodetic latitude (§11.1, §11.6–11.7)
Geocentric latitude is measured from Earth's center; geodetic latitude uses the standard ellipsoid normal, differing by up to 0.19°. Flattening and eccentricity define the ellipsoid; iterative or closed formulas convert rectangular to geodetic coordinates.

## 2. Astronomical concepts and reference frames (§11.2–11.3)
Celestial sphere, right ascension and declination, ecliptic, equinoxes, precession and nutation. Topocentric, geocentric and heliocentric frames; Earth-centered inertial and Earth-fixed frames; ICRS/ICRF reference; local horizon coordinates for observations and launches.

## 3. Definition and measurement of time (§11.4)
Solar versus sidereal time; UTC, UT1, TAI, TT and GPS time; leap seconds; Julian date and J2000 epoch. These time scales differ by Earth-rotation and relativistic corrections essential for precise orbit work.

## 4. Orbital elements (§11.5)
Six Keplerian elements: semi-major axis a, eccentricity e, inclination i, right ascension of ascending node Ω, argument of perigee ω, and true (or mean) anomaly. They fix orbit size, shape, orientation and spacecraft position.

## 5. Coordinate transformations (§11.8–11.10)
A 3–1–3 rotation sequence converts orbital elements via perifocal coordinates to inertial state; inverse formulas recover elements from r and v. Equinoctial elements avoid singularities at i = 0 or e = 0.

## 6. f- and g-series (§11.11)
Lagrange's f and g coefficients express position and velocity at any time as linear combinations of the initial state: r(t) = f r0 + g v0. Series in time, eccentric anomaly or universal variables.

## 7. Hohmann transfer and optimum coplanar transfer (§12.1)
A two-impulse ellipse tangent to two circular orbits; transfer time is half an ellipse period. It minimizes total Δv among two-impulse transfers for radius ratios below about 11.94. Workhorse of orbit-raising.

## 8. Faster and multiple-impulse transfers (§12.2–12.3)
Faster transfers use an ellipse tangent to the initial orbit that intersects the final circle, trading extra Δv for time. Three-impulse high-apogee Hohmann transfers win for radius ratios above 11.939, with very large apogees.

## 9. Transfers involving elliptical and intersecting orbits (§12.4–12.6)
Hohmann transfers from circular to elliptical and elliptical to circular, plus two-impulse transfer between intersecting ellipses via their common point. Optimization uses vis-viva, transfer geometry and the impulse equations derived from them.

## 10. Gravity losses (§12.7)
Finite-thrust burns and off-optimal steering waste Δv compared with instantaneous impulses. Gravity losses depend on thrust level, burn duration, initial orbit and thrust-angle program; they are added as gross Δv.

## 11. Orbital plane changes (§13.1–13.6)
Plane change costs Δv = 2v sin(Δi/2), cheapest at high altitude and low speed; changes in Ω and i follow a spherical triangle. Combined altitude-inclination transfers, split plane changes and high-altitude burns save propellant.

## 12. Phasing orbits (§14)
Phasing orbits adjust arrival timing so a satellite reaches a specified point or longitude in the final orbit, for rendezvous or geostationary slots. Low phasing orbits lie inside the transfer, high ones outside.

## 13. Rendezvous phases and hold points (§15.1–15.4)
Rendezvous proceeds from far-range transfer to the last hold point, then terminal phase and final approach. Clohessy–Wiltshire targeting, impulse timing, sensors (radar, lidar), hold points, abort and safety constraints structure the flight.

## 14. Operational rendezvous: Shuttle, ISS and ATV (§15.5–15.7)
Shuttle, ATV and ISS rendezvous exemplify operations: OMS-1/OMS-2 burns, phasing, Transition Initiation (TI) at about 15 km, braking schedules, hold points, and V-bar/R-bar approaches; ATV also reboosts the station.

## 15. Mission design trade-offs in transfer (§12–15, synthesis)
Choosing a transfer means trading Δv, time of flight, launch window, phasing geometry, plane-change location, rendezvous sensing and abort options. Impulsive Hohmann/bi-elliptic templates set the baseline; finite burns and errors add margins.
