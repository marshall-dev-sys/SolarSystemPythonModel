from skyfield.api import load
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import time

planets = load('de421.bsp')
venus = planets['venus']
mercury = planets['mercury']
mars = planets['mars']
jupiter = planets['jupiter barycenter']
saturn = planets['saturn barycenter']
sun = planets['sun']
earth = planets['earth']
uranus = planets['uranus barycenter']
neptune = planets['neptune barycenter']
pluto = planets['pluto barycenter']

ts = load.timescale()

plt.ion()
fig = plt.figure(figsize=(20, 10))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('black')
ax.set_box_aspect([1, 1, 0.1])

# Mars orbit
start_dateMrO = ts.utc(2023, 12, 14)
end_dateMrO = ts.utc(2026, 1, 1)
datesMrO = ts.utc(2023, 12, np.arange(1, 688))
mars_orbit_x, mars_orbit_y, mars_orbit_z = [], [], []

for dateMrO in datesMrO:
    astrometricMrO = earth.at(dateMrO).observe(mars)
    raMrO, decMrO, distanceMrO = astrometricMrO.radec()
    raMrO_radians = np.radians(raMrO._degrees)
    decMrO_radians = np.radians(decMrO._degrees)
    x = distanceMrO.au * np.cos(decMrO_radians) * np.cos(raMrO_radians)
    y = distanceMrO.au * np.cos(decMrO_radians) * np.sin(raMrO_radians)
    z = distanceMrO.au * np.sin(decMrO_radians)
    mars_orbit_x.append(x)
    mars_orbit_y.append(y)
    mars_orbit_z.append(z)

start_dateEO = ts.utc(2023, 12, 14)
end_dateEO = ts.utc(2024, 1, 1)
datesEO = ts.utc(2023, 12, np.arange(1, 366))

earth_orbit_x, earth_orbit_y, earth_orbit_z = [], [], []

for dateEO in datesEO:
    astrometricEO = sun.at(dateEO).observe(earth)
    raEO, decEO, distanceEO = astrometricEO.radec()
    raEO_radians = np.radians(raEO._degrees)
    decEO_radians = np.radians(decEO._degrees)
    x = distanceEO.au * np.cos(decEO_radians) * np.cos(raEO_radians)
    y = distanceEO.au * np.cos(decEO_radians) * np.sin(raEO_radians)
    z = distanceEO.au * np.sin(decEO_radians)
    earth_orbit_x.append(x)
    earth_orbit_y.append(y)
    earth_orbit_z.append(z)

while True:
    t = ts.now()
    ax.clear()

    # Sun
    sunx, suny, sunz = 0, 0, 0
    ax.scatter(sunx, suny, sunz, c='orange', marker='o', s=35, label='Sun')
    ax.text(sunx, suny, sunz, '      Sun', color='white', fontsize=4)

    # Mercury
    astrometricM = earth.at(t).observe(mercury)
    raM, decM, distanceM = astrometricM.radec()
    raM_radians = np.radians(raM._degrees)
    decM_radians = np.radians(decM._degrees)
    mercury_x = distanceM.au * np.cos(decM_radians) * np.cos(raM_radians)
    mercury_y = distanceM.au * np.cos(decM_radians) * np.sin(raM_radians)
    mercury_z = distanceM.au * np.sin(decM_radians)
    ax.scatter(mercury_x, mercury_y, mercury_z, c='pink', marker='o', s=5, label='Mercury')
    ax.text(mercury_x, mercury_y, mercury_z, '  Mercury', color='white', fontsize=4)

    # Venus
    astrometricV = earth.at(t).observe(venus)
    raV, decV, distanceV = astrometricV.radec()
    raV_radians = np.radians(raV._degrees)
    decV_radians = np.radians(decV._degrees)
    venus_x = distanceV.au * np.cos(decV_radians) * np.cos(raV_radians)
    venus_y = distanceV.au * np.cos(decV_radians) * np.sin(raV_radians)
    venus_z = distanceV.au * np.sin(decV_radians)
    ax.scatter(venus_x, venus_y, venus_z, c='palegoldenrod', marker='o', s=3, label='Venus')
    ax.text(venus_x, venus_y, venus_z, '     Venus', color='white', fontsize=4)

    # Earth
    astrometricE = sun.at(t).observe(earth)
    raE, decE, distanceE = astrometricE.radec()
    print("Earth distance from the sun is:", distanceE.au)
    raE_radians = np.radians(raE._degrees)
    decE_radians = np.radians(decE._degrees)
    earth_x = distanceE.au * np.cos(decE_radians) * np.cos(raE_radians)
    earth_y = distanceE.au * np.cos(decE_radians) * np.sin(raE_radians)
    earth_z = distanceE.au * np.sin(decE_radians)
    ax.scatter(distanceE.au, earth_y, earth_z, c='royalblue', marker='o', s=4, label='Earth')
    ax.text(earth_x, earth_y, earth_z, '     Earth', color='white', fontsize=4)
    ax.plot3D(earth_orbit_x, earth_orbit_y, earth_orbit_z, color='white', label='Earth Orbit', linewidth=0.5)

    # Mars
    astrometricMr = earth.at(t).observe(mars)
    raMr, decMr, distanceMr = astrometricMr.radec()
    raMr_radians = np.radians(raMr._degrees)
    decMr_radians = np.radians(decMr._degrees)
    mars_x = distanceMr.au * np.cos(decMr_radians) * np.cos(raMr_radians)
    mars_y = distanceMr.au * np.cos(decMr_radians) * np.sin(raMr_radians)
    mars_z = distanceMr.au * np.sin(decMr_radians)
    ax.scatter(mars_x, mars_y, mars_z, c='firebrick', marker='o', s=2, label='Mars')
    ax.text(mars_x, mars_y, mars_z, '     Mars', color='white', fontsize=4)
    # ax.plot3D(mars_orbit_x, mars_orbit_y, mars_orbit_z, color='white', label='Mars Orbit', linewidth=0.5)

    # Jupiter
    astrometricJ = earth.at(t).observe(jupiter)
    raJ, decJ, distanceJ = astrometricJ.radec()
    raJ_radians = np.radians(raJ._degrees)
    decJ_radians = np.radians(decJ._degrees)
    jupiter_x = distanceJ.au * np.cos(decJ_radians) * np.cos(raJ_radians)
    jupiter_y = distanceJ.au * np.cos(decJ_radians) * np.sin(raJ_radians)
    jupiter_z = distanceJ.au * np.sin(decJ_radians)
    ax.scatter(jupiter_x, jupiter_y, jupiter_z, c='tan', marker='o', s=43, label='Jupiter')
    ax.text(jupiter_x, jupiter_y, jupiter_z, '    Jupiter', color='white', fontsize=4)

    # Saturn
    astrometricS = earth.at(t).observe(saturn)
    raS, decS, distanceS = astrometricS.radec()
    raS_radians = np.radians(raS._degrees)
    decS_radians = np.radians(decS._degrees)
    saturn_x = distanceS.au * np.cos(decS_radians) * np.cos(raS_radians)
    saturn_y = distanceS.au * np.cos(decS_radians) * np.sin(raS_radians)
    saturn_z = distanceS.au * np.sin(decS_radians)
    ax.scatter(saturn_x, saturn_y, saturn_z, c='peachpuff', marker='o', s=36, label='Saturn')
    ax.text(saturn_x, saturn_y, saturn_z, '    Saturn', color='white', fontsize=4)

    # Uranus
    astrometricU = earth.at(t).observe(uranus)
    raU, decU, distanceU = astrometricU.radec()
    raU_radians = np.radians(raU._degrees)
    decU_radians = np.radians(decU._degrees)
    uranus_x = distanceU.au * np.cos(decU_radians) * np.cos(raU_radians)
    uranus_y = distanceU.au * np.cos(decU_radians) * np.sin(raU_radians)
    uranus_z = distanceU.au * np.sin(decU_radians)
    ax.scatter(uranus_x, uranus_y, uranus_z, c='cyan', marker='o', s=16, label='Uranus')
    ax.text(uranus_x, uranus_y, uranus_z, '     Uranus', color='white', fontsize=4)

    # Neptune
    astrometricN = earth.at(t).observe(neptune)
    raN, decN, distanceN = astrometricN.radec()
    raN_radians = np.radians(raN._degrees)
    decN_radians = np.radians(decN._degrees)
    neptune_x = distanceN.au * np.cos(decN_radians) * np.cos(raN_radians)
    neptune_y = distanceN.au * np.cos(decN_radians) * np.sin(raN_radians)
    neptune_z = distanceN.au * np.sin(decN_radians)
    ax.scatter(neptune_x, neptune_y, neptune_z, c='steelblue', marker='o', s=15, label='Neptune')
    ax.text(neptune_x, neptune_y, neptune_z, '     Neptune', color='white', fontsize=4)

    # Pluto
    astrometricP = earth.at(t).observe(pluto)
    raP, decP, distanceP = astrometricP.radec()
    raP_radians = np.radians(raP._degrees)
    decP_radians = np.radians(decP._degrees)
    pluto_x = distanceP.au * np.cos(decP_radians) * np.cos(raP_radians)
    pluto_y = distanceP.au * np.cos(decP_radians) * np.sin(raP_radians)
    pluto_z = distanceP.au * np.sin(decP_radians)
    ax.scatter(pluto_x, pluto_y, pluto_z, c='bisque', marker='o', s=1, label='Pluto')
    ax.text(pluto_x, pluto_y, pluto_z, '     Pluto', color='white', fontsize=4)

    ax.set_xlim(-35, 40)
    ax.set_xticks(np.arange(-45, 35, 10))

    ax.set_xlabel('X Axis Astronomical unit')
    ax.set_ylabel('Y Axis Astronomical unit')
    ax.set_zlabel('Z Axis Astronomical unit')

    ax.legend()
    plt.tight_layout()
    plt.draw()
    plt.pause(0.5)
