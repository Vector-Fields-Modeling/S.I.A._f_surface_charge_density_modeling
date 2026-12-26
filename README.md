# Morin Electrode Focus — Surface Charge Density Modeling

This component implements the mathematical modeling and analytical simulation of the **surface charge density $\(\sigma\)$** behavior along the contour of the Morin variational electrode geometry. It maps out electrostatic boundary conditions, tracks charge concentration gradients near geometric singular structures, and provides direct comparisons against baseline equivalent spherical configurations.

## 📊 Visual Output

The script generates an exhaustive scientific layout analyzing the boundary behavior across three critical manufacturing stations:
* **Asymptotic Scaling Curve:** Plots the localized evolution of $\sigma(x)$ from the high-field capillary tip up to the macroscopic equatorial limit, evaluating localized compression mechanics.
* **Workstation Physical Markers:** Dynamically labels performance thresholds including the maximum field divergence at the Orifice Lip $\(x \approx 0\)$, the geometric acceleration boundary at the Inflection point $\(x = 0.17$ mm), and the baseline reference state at the mechanical Equator $\(x = 4.38$ mm\)$.

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Computes electrostatic field constraints based on the structural profile thickness, defining the local density via boundary layer rules:
  $\[\sigma(x) = \epsilon_0 \cdot E_{\text{max}} \cdot \left(\frac{r_{\text{min}}}{r(x)}\right)\]$
  safeguarding computational metrics against grid singularities up to a calibrated electrical stress limit of $5.0 \times 10^{11}$ V/m.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Employs advanced standard MathText parsing (via LaTeX `$\sigma$` formatting vectors) to plot crisp, publication-ready physical graphs suitable for laboratory analysis.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
 ```bash
 pip install numpy matplotlib
 ```

2. Run the computational physics script:
 ```bash
 python surface_charge_density_modeling.py
 ```
## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
