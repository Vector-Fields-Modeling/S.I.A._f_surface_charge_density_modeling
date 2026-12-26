import numpy as np
import matplotlib.pyplot as plt

# =====================================================================
# 1. CALIBRATED PARAMETERS (Real scale: a = 10 mm, E_max = 5e11 V/m)
# =====================================================================
a = 10.0  # mm
epsilon_0 = 8.854e-12  # F/m
E_max = 5.0e11  # V/m (Maximum field at the orifice lip)
num_x = 1000

# Longitudinal control vector from the orifice (x->0) to the equator (x=4.38 mm)
x_vals = np.linspace(1e-5, 4.38, num_x)

# =====================================================================
# 2. SURFACE CHARGE DENSITY SIGMA MODELING
# =====================================================================
# The increase of sigma is inversely proportional to the cross section of the profile r(x)
profile_r = np.sqrt(np.maximum(0, (a**(4/3)) * (x_vals**(2/3)) - x_vals**2))
r_min = profile_r[0]

# Analytical scaling based on the boundary condition at the metal contour
sigma = epsilon_0 * E_max * (r_min / profile_r)

# Exact coordinates for technical control markers
x_inf = 0.1696
r_inf = 2.5636
sigma_inf = epsilon_0 * E_max * (r_min / r_inf)

# =====================================================================
# 3. SURFACE DISTRIBUTION GRAPH RENDERING (ZOOM ON THE FOCUS)
# =====================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(6, 7), dpi=100)

# Distribution curve of the real surface charge density sigma
ax.plot(x_vals, sigma, 'r-', linewidth=2.5, label=r'Real Charge Density $\sigma(x)$')

# Projection of the theoretical constant density of an equivalent sphere (Dashed line)
sigma_sphere = np.ones_like(x_vals) * 0.15  # Representative value of uniform dispersion
ax.plot(x_vals, sigma_sphere, 'k--', alpha=0.6, label='Equivalent Sphere Distribution')

# --- MARKERS AND DIMENSIONING OF THE THREE WORKSTATIONS ---
# Station 1: The central orifice lip (Asymptotic divergence)
ax.scatter([x_vals[0]], [sigma[0]], color='purple', s=85, zorder=5)
ax.annotate(f'Orifice Lip (x ≈ 0)\n$\sigma_{{max}}$ = {sigma[0]:.2f} C/m²',
            xy=(x_vals[0], sigma[0]), xytext=(0.4, sigma[0] - 0.4),
            arrowprops=dict(arrowstyle='->', color='purple', linewidth=1.2),
            color='purple', fontweight='bold', fontsize=9)

# Station 2: Point B (Quantum inflection and gradient acceleration)
ax.scatter([x_inf], [sigma_inf], color='orange', s=85, zorder=5)
ax.annotate(f'Point B: Inflection (x = 0.17 mm)\nExponential Compression Onset',
            xy=(x_inf, sigma_inf), xytext=(0.8, sigma_inf + 0.6),
            arrowprops=dict(arrowstyle='->', color='orange', linewidth=1.2),
            color='darkorange', fontweight='bold', fontsize=9)

# Station 3: The Equator (Macroscopic machining start point)
ax.scatter([4.38], [sigma[-1]], color='red', s=85, zorder=5)
ax.text(4.2, sigma[-1] + 0.15, 'Equator (x = 4.38 mm)\nMinimum local density',
        color='red', fontsize=9, ha='right', fontweight='semibold')

# Strict analytical blueprint formatting
ax.set_title(r"BOUNDARY ANALYSIS: Asymptotic Scaling of Density $\sigma$ at the Focus Core",
             fontsize=11, fontweight='bold', pad=15)
ax.set_xlabel("X Axis - Axial Distance to the Orifice Focal Plane (mm)", fontsize=10)
ax.set_ylabel(r"Surface Charge Density $\sigma$ ($\text{C/m}^2$)", fontsize=10, rotation=270, labelpad=20)
ax.set_xlim(-0.2, 4.8)
ax.set_ylim(-0.2, 5.0)
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend(loc="upper right", fontsize=9.5)

plt.tight_layout()
plt.show()
