import matplotlib
import numpy as np
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.patches as mpatches

# On désactive le vrai LaTeX pour éviter les boucles infinies dans WSL
matplotlib.rcParams['text.usetex'] = False

# On utilise le moteur mathématique intégré et on définit la police
matplotlib.rcParams['mathtext.fontset'] = 'cm'
matplotlib.rcParams['font.family'] = 'serif'

# L'import de pyplot doit se faire après les réglages de configuration
import matplotlib.pyplot as plt

# ============================================================
# 100 QUESTIONS — Automatismes de calcul — Terminale Maths Spé
# ============================================================

QUESTIONS = [
# ─── FRACTIONS & SIMPLIFICATIONS ───────────────────────────
(1,  "Fractions",    1, r"Simplifier $\dfrac{3}{4} \div \dfrac{9}{8}$",
     r"$= \dfrac{3}{4} \times \dfrac{8}{9} = \dfrac{24}{36} = \dfrac{2}{3}$"),

(2,  "Fractions",    2, r"Calculer $\dfrac{2}{3} + \dfrac{1}{6}$ puis diviser par $\dfrac{5}{4}$",
     r"$\dfrac{5}{6} \div \dfrac{5}{4} = \dfrac{5}{6}\times\dfrac{4}{5} = \dfrac{2}{3}$"),

(3,  "Fractions",    2, r"Simplifier $\dfrac{x^2 - 4}{x - 2}$",
     r"$= \dfrac{(x-2)(x+2)}{x-2} = x+2\quad(x\neq 2)$"),

(4,  "Fractions",    3, r"Calculer $\dfrac{1}{a+1} - \dfrac{1}{a}$",
     r"$= \dfrac{a - (a+1)}{a(a+1)} = \dfrac{-1}{a(a+1)}$"),

(5,  "Fractions",    2, r"Simplifier $\dfrac{6x^3 y^2}{9x^2 y^4}$",
     r"$= \dfrac{2x}{3y^2}$"),

(6,  "Fractions",    2, r"Réduire $\dfrac{3}{x-1} + \dfrac{2}{x+1}$",
     r"$= \dfrac{3(x+1)+2(x-1)}{(x-1)(x+1)} = \dfrac{5x+1}{x^2-1}$"),

(7,  "Fractions",    3, r"Simplifier $\dfrac{\dfrac{1}{x} - \dfrac{1}{y}}{\dfrac{1}{x} + \dfrac{1}{y}}$",
     r"$= \dfrac{y - x}{y + x}$"),

# ─── PUISSANCES & NOTATION SCIENTIFIQUE ─────────────────────
(8,  "Puissances",   1, r"Calculer $2^{-3} \times 4^2$",
     r"$2^{-3}\times 2^4 = 2^1 = 2$"),

(9,  "Puissances",   2, r"Simplifier $(3\times 10^5)\times(4\times 10^{-3})$",
     r"$= 12\times 10^2 = 1{,}2\times 10^3$"),

(10, "Puissances",   2, r"Écrire en notation scientifique $0{,}000042$",
     r"$= 4{,}2\times 10^{-5}$"),

(11, "Puissances",   2, r"Calculer $(10^6)^{1/2}$",
     r"$= 10^3 = 1000$"),

(12, "Puissances",   3, r"Simplifier $(8a^6 b^3)^{2/3}$",
     r"$8^{2/3}=4;\;a^4;\;b^2 \Rightarrow 4a^4b^2$"),

(13, "Puissances",   2, r"Calculer $\left(\dfrac{2^5}{2^3}\right)^2$",
     r"$= (2^2)^2 = 2^4 = 16$"),

# ─── IDENTITÉS REMARQUABLES ─────────────────────────────────
(14, "Id. remarquables", 1, r"Développer $(x+3)^2$",
     r"$= x^2 + 6x + 9$"),

(15, "Id. remarquables", 1, r"Développer $(2x - 5)^2$",
     r"$= 4x^2 - 20x + 25$"),

(16, "Id. remarquables", 1, r"Développer $(x+4)(x-4)$",
     r"$= x^2 - 16$"),

(17, "Id. remarquables", 2, r"Factoriser $9x^2 - 12x + 4$",
     r"$= (3x-2)^2$"),

(18, "Id. remarquables", 2, r"Factoriser $25 - 4x^2$",
     r"$= (5-2x)(5+2x)$"),

(19, "Id. remarquables", 2, r"Développer $(x^2 + 1)^2 - (x^2 - 1)^2$",
     r"$= [(x^2+1)+(x^2-1)][(x^2+1)-(x^2-1)] = 2x^2\cdot 2 = 4x^2$"),

(20, "Id. remarquables", 2, r"Développer $(a+b)^3$",
     r"$= a^3 + 3a^2b + 3ab^2 + b^3$"),

(21, "Id. remarquables", 3, r"Factoriser $x^3 - 8$",
     r"$= (x-2)(x^2+2x+4)$"),

(22, "Id. remarquables", 3, r"Simplifier $\dfrac{(x+h)^2 - x^2}{h}$ quand $h\neq 0$",
     r"$= \dfrac{2xh+h^2}{h} = 2x+h$"),

(23, "Id. remarquables", 2, r"Développer et réduire $(2x+1)^2 - (x-3)^2$",
     r"$= (4x^2+4x+1)-(x^2-6x+9) = 3x^2+10x-8$"),

# ─── DOUBLES DÉVELOPPEMENTS / FACTORISATIONS ────────────────
(24, "Développements", 2, r"Développer $(x+2)(x^2 - 2x + 4)$",
     r"$= x^3 - 2x^2+4x+2x^2-4x+8 = x^3+8$"),

(25, "Développements", 2, r"Développer $(2x-1)(3x+4)$",
     r"$= 6x^2+8x-3x-4 = 6x^2+5x-4$"),

(26, "Développements", 2, r"Factoriser $x^3 - 3x^2 - x + 3$",
     r"$= x^2(x-3)-(x-3) = (x-3)(x^2-1) = (x-3)(x-1)(x+1)$"),

(27, "Développements", 3, r"Factoriser $2x^3 + 3x^2 - 8x - 12$",
     r"$= x^2(2x+3)-4(2x+3) = (2x+3)(x^2-4) = (2x+3)(x-2)(x+2)$"),

(28, "Développements", 3, r"Développer $(x-1)(x+1)(x^2+1)$",
     r"$= (x^2-1)(x^2+1) = x^4-1$"),

(29, "Développements", 2, r"Développer $(3a - 2b)^2 + (3a+2b)^2$",
     r"$= 2(9a^2+4b^2) = 18a^2+8b^2$"),

# ─── EXPONENTIELLES ─────────────────────────────────────────
(30, "Exponentielles", 1, r"Simplifier $e^2 \times e^{-5}$",
     r"$= e^{-3}$"),

(31, "Exponentielles", 2, r"Résoudre $e^x = e^{3x-2}$",
     r"$x = 3x-2 \Rightarrow x = 1$"),

(32, "Exponentielles", 2, r"Dériver $f(x) = e^{3x-1}$",
     r"$f'(x) = 3e^{3x-1}$"),

(33, "Exponentielles", 2, r"Résoudre $e^{2x} - 3e^x + 2 = 0$",
     r"$u=e^x$: $(u-1)(u-2)=0 \Rightarrow x=0$ ou $x=\ln 2$"),

(34, "Exponentielles", 2, r"Dériver $f(x) = x^2 e^x$",
     r"$f'(x) = 2xe^x + x^2 e^x = (x^2+2x)e^x$"),

(35, "Exponentielles", 3, r"Résoudre $e^{2x} - 5e^x + 6 = 0$",
     r"$u=e^x$: $(u-2)(u-3)=0 \Rightarrow x=\ln 2$ ou $x=\ln 3$"),

(36, "Exponentielles", 2, r"Calculer $\lim_{x\to+\infty} x\,e^{-x}$",
     r"$= 0$ (croissances comparées : $e^x\gg x$)"),

# ─── LOGARITHMES ────────────────────────────────────────────
(37, "Logarithmes", 1, r"Calculer $\ln(e^4)$",
     r"$= 4$"),

(38, "Logarithmes", 2, r"Simplifier $\ln 4 + \ln 25 - \ln 2$",
     r"$= \ln\!\dfrac{4\times 25}{2} = \ln 50$"),

(39, "Logarithmes", 2, r"Résoudre $\ln x + \ln(x-1) = \ln 6$",
     r"$x(x-1)=6 \Rightarrow x^2-x-6=0 \Rightarrow x=3$"),

(40, "Logarithmes", 2, r"Dériver $f(x) = \ln(2x+1)$",
     r"$f'(x) = \dfrac{2}{2x+1}$"),

(41, "Logarithmes", 3, r"Résoudre $\ln(x^2-1) = \ln(x+1) + \ln 2$",
     r"$(x+1)(x-1)=2(x+1) \Rightarrow x-1=2 \Rightarrow x=3$"),

(42, "Logarithmes", 2, r"Calculer $\lim_{x\to +\infty} \dfrac{\ln x}{\sqrt{x}}$",
     r"$= 0$ (croissances comparées)"),

(43, "Logarithmes", 2, r"Dériver $f(x) = x\ln x - x$",
     r"$f'(x) = \ln x + 1 - 1 = \ln x$"),

# ─── DÉRIVÉES ───────────────────────────────────────────────
(44, "Dérivées", 1, r"Dériver $f(x) = 5x^3 - 2x + 7$",
     r"$f'(x) = 15x^2 - 2$"),

(45, "Dérivées", 2, r"Dériver $g(x) = (2x+1)^4$",
     r"$g'(x) = 8(2x+1)^3$"),

(46, "Dérivées", 2, r"Dériver $h(x) = \dfrac{\ln x}{x}$",
     r"$h'(x) = \dfrac{1-\ln x}{x^2}$"),

(47, "Dérivées", 2, r"Dériver $f(x) = \sqrt{x^2+1}$",
     r"$f'(x) = \dfrac{x}{\sqrt{x^2+1}}$"),

(48, "Dérivées", 3, r"Dériver $f(x) = e^{x\ln x} = x^x$",
     r"$f'(x) = x^x(1+\ln x)$"),

(49, "Dérivées", 2, r"Dériver $f(x) = \dfrac{e^x}{x+1}$",
     r"$f'(x) = \dfrac{xe^x}{(x+1)^2}$"),

(50, "Dérivées", 3, r"Dériver $f(x) = \ln\!\left(\dfrac{x+1}{x-1}\right)$",
     r"$f'(x) = \dfrac{-2}{x^2-1}$"),

# ─── ÉQUATIONS ──────────────────────────────────────────────
(51, "Équations", 1, r"Résoudre $3(x-2) = 2x+1$",
     r"$3x-6=2x+1 \Rightarrow x=7$"),

(52, "Équations", 2, r"Résoudre $2x^2 - 5x - 3 = 0$",
     r"$\Delta=49 \Rightarrow x=3$ ou $x=-\dfrac{1}{2}$"),

(53, "Équations", 2, r"Résoudre $|2x-3| = 5$",
     r"$x=4$ ou $x=-1$"),

(54, "Équations", 2, r"Résoudre le système $\begin{cases}2x+y=5\\x-y=1\end{cases}$",
     r"Addition : $3x=6 \Rightarrow x=2,\;y=1$"),

(55, "Équations", 3, r"Résoudre $\dfrac{1}{x+1}+\dfrac{1}{x-1}=1$",
     r"$2x=x^2-1 \Rightarrow x^2-2x-1=0 \Rightarrow x=1\pm\sqrt{2}$"),

(56, "Équations", 2, r"Résoudre $x^2 - x - 6 \leq 0$",
     r"$(x-3)(x+2)\leq 0 \Rightarrow x\in[-2\,;\,3]$"),

(57, "Équations", 3, r"Résoudre $\dfrac{2x-1}{x+3} \geq 0$",
     r"$x\in\,]-\infty\,;\,-3[\;\cup\;\left[\dfrac{1}{2}\,;+\infty\right[$"),

(58, "Équations", 2, r"Résoudre $-3x + 6 > 0$",
     r"Division par $-3$ (sens $\!\curvearrowleft$) : $x < 2$"),

# ─── LIMITES ────────────────────────────────────────────────
(59, "Limites", 1, r"Calculer $\lim_{x\to+\infty} \dfrac{3x^2-x+1}{x^2}$",
     r"$= \lim\!\left(3-\dfrac{1}{x}+\dfrac{1}{x^2}\right) = 3$"),

(60, "Limites", 2, r"Calculer $\lim_{x\to 0} \dfrac{e^x - 1}{x}$",
     r"$= e'(0) = 1$"),

(61, "Limites", 2, r"Lever l'indétermination $\lim_{x\to 2}\dfrac{x^2-3x+2}{x^2-4}$",
     r"$= \lim_{x\to 2}\dfrac{(x-1)(x-2)}{(x-2)(x+2)} = \dfrac{1}{4}$"),

(62, "Limites", 2, r"Calculer $\lim_{x\to+\infty}\dfrac{\ln x}{\sqrt{x}}$",
     r"$= 0$ (croissances comparées)"),

(63, "Limites", 3, r"Calculer $\lim_{x\to 0^+} x\ln x$",
     r"$= 0$ (croissances comparées : $|\ln x| \ll \dfrac{1}{x}$)"),

(64, "Limites", 2, r"Calculer $\lim_{x\to+\infty}\dfrac{e^x}{x^{100}}$",
     r"$= +\infty$ (l'exponentielle l'emporte sur tout polynôme)"),

# ─── SUITES ─────────────────────────────────────────────────
(65, "Suites", 1, r"Suite arithmétique $u_0=3,\;r=-2$. Donner $u_4$.",
     r"$u_4 = 3+4\times(-2) = -5$"),

(66, "Suites", 1, r"Suite géométrique $u_1=6,\;q=\tfrac{1}{3}$. Donner $u_4$.",
     r"$u_4 = 6\times\left(\tfrac{1}{3}\right)^3 = \dfrac{2}{9}$"),

(67, "Suites", 2, r"Calculer $S = \displaystyle\sum_{k=0}^{5}(2k+1)$",
     r"$= 1+3+5+7+9+11 = 36$"),

(68, "Suites", 2, r"Suite géo. $u_0=1,\;q=2$. Calculer $\displaystyle\sum_{k=0}^{9}u_k$.",
     r"$S = \dfrac{2^{10}-1}{2-1} = 1023$"),

(69, "Suites", 2, r"$u_{n+1}=2u_n-1,\;u_0=3$. Poser $v_n=u_n-1$. Montrer que $(v_n)$ est géom. et donner $u_n$.",
     r"$v_{n+1}=2v_n$, $v_0=2$, $v_n=2^{n+1} \Rightarrow u_n=2^{n+1}+1$"),

(70, "Suites", 3, r"Montrer que $u_n = \dfrac{3^n+1}{2}$ vérifie $u_{n+1}=\dfrac{3u_n+u_n}{2}$... Simplifier $u_{n+1}$.",
     r"$u_{n+1}=\dfrac{3^{n+1}+1}{2}$ — se déduit directement de la formule"),

# ─── PROBABILITÉS ───────────────────────────────────────────
(71, "Probabilités", 1, r"$P(A)=0{,}3$, $P(B|A)=0{,}5$. Calculer $P(A\cap B)$.",
     r"$P(A\cap B) = 0{,}3\times 0{,}5 = 0{,}15$"),

(72, "Probabilités", 2, r"$X\sim\mathcal{B}(10\,;\,0{,}4)$. Calculer $P(X=3)$ (4 déc.).",
     r"$\binom{10}{3}(0{,}4)^3(0{,}6)^7 \approx 0{,}2150$"),

(73, "Probabilités", 2, r"$X\sim\mathcal{B}(20\,;\,0{,}3)$. Donner $E(X)$ et $V(X)$.",
     r"$E(X)=6\;;\;V(X)=4{,}2$"),

(74, "Probabilités", 2, r"$P(A)=0{,}6$, $P(B)=0{,}5$, $P(A\cup B)=0{,}8$. $A$ et $B$ indépendants ?",
     r"$P(A\cap B)=0{,}3=P(A)\times P(B)$ → OUI"),

(75, "Probabilités", 3, r"Loi des grands nombres : $X_i$ i.i.d., $E(X_i)=\mu$. Que vaut $\overline{X}_n$ quand $n\to\infty$ ?",
     r"$\overline{X}_n \xrightarrow[n\to\infty]{P} \mu$"),

(76, "Probabilités", 2, r"Variable continue $X$ de densité $f(x)=2x$ sur $[0;1]$. Calculer $E(X)$.",
     r"$E(X)=\int_0^1 2x^2\,dx = \left[\dfrac{2x^3}{3}\right]_0^1 = \dfrac{2}{3}$"),

# ─── INTÉGRALES ─────────────────────────────────────────────
(77, "Intégrales", 1, r"Calculer $\displaystyle\int_0^2(3x^2-2x)\,dx$",
     r"$\left[x^3-x^2\right]_0^2 = 4$"),

(78, "Intégrales", 2, r"Calculer $\displaystyle\int_1^e \ln x\,dx$",
     r"IPP : $\left[x\ln x - x\right]_1^e = 1$"),

(79, "Intégrales", 2, r"Calculer $\displaystyle\int_0^1 xe^x\,dx$",
     r"IPP : $\left[xe^x - e^x\right]_0^1 = 1$"),

(80, "Intégrales", 2, r"Calculer $\displaystyle\int_1^4 \dfrac{1}{\sqrt{x}}\,dx$",
     r"$\left[2\sqrt{x}\right]_1^4 = 4-2 = 2$"),

(81, "Intégrales", 3, r"Calculer $\displaystyle\int_0^1 \dfrac{2x}{x^2+1}\,dx$",
     r"$\left[\ln(x^2+1)\right]_0^1 = \ln 2$"),

(82, "Intégrales", 2, r"Calculer $\displaystyle\int_0^{\pi} \sin x\,dx$",
     r"$\left[-\cos x\right]_0^{\pi} = -(-1)+1 = 2$"),

# ─── TRIGONOMÉTRIE & COMPLEXES ───────────────────────────────
(83, "Trigo / Complexes", 1, r"Donner $\cos\!\left(\dfrac{\pi}{3}\right)$ et $\sin\!\left(\dfrac{\pi}{3}\right)$.",
     r"$\cos\!\dfrac{\pi}{3}=\dfrac{1}{2}\;;\;\sin\!\dfrac{\pi}{3}=\dfrac{\sqrt{3}}{2}$"),

(84, "Trigo / Complexes", 2, r"Simplifier $\cos^2\theta + \sin^2\theta - 1$",
     r"$= 0$ (relation fondamentale)"),

(85, "Trigo / Complexes", 2, r"Écrire $z = 1 + i\sqrt{3}$ sous forme exponentielle.",
     r"$|z|=2,\;\arg z=\dfrac{\pi}{3} \Rightarrow z=2e^{i\pi/3}$"),

(86, "Trigo / Complexes", 2, r"Calculer $(1+i)^8$",
     r"$1+i = \sqrt{2}\,e^{i\pi/4}$, d'où $(1+i)^8 = 16$"),

(87, "Trigo / Complexes", 3, r"Résoudre dans $\mathbb{C}$ : $z^2 + 2z + 5 = 0$",
     r"$\Delta = -16 \Rightarrow z = -1\pm 2i$"),

# ─── GÉOMÉTRIE ANALYTIQUE ───────────────────────────────────
(88, "Géométrie", 2, r"Vecteurs $\vec{u}=(3;-1)$ et $\vec{v}=(2;6)$. Calculer $\vec{u}\cdot\vec{v}$.",
     r"$3\times 2+(-1)\times 6 = 0$ → perpendiculaires"),

(89, "Géométrie", 2, r"Droite passant par $A(1;2)$ de vecteur $\vec{d}=(3;-1)$. Équation cartésienne ?",
     r"$\vec{n}=(1;3)$ : $1(x-1)+3(y-2)=0 \Rightarrow x+3y-7=0$"),

(90, "Géométrie", 3, r"Distance de $P(1;2)$ à la droite $3x-4y+5=0$.",
     r"$d = \dfrac{|3\times1-4\times2+5|}{\sqrt{9+16}} = \dfrac{|0|}{5} = 0$"),

# ─── FONCTIONS & TABLEAUX DE VARIATION ──────────────────────
(91, "Fonctions", 2, r"$f(x)=x^3-3x$. Donner les extrema locaux.",
     r"$f'(x)=3x^2-3=0 \Rightarrow x=\pm1$. Max en $-1$ : $f(-1)=2$; Min en $1$ : $f(1)=-2$"),

(92, "Fonctions", 2, r"$f(x)=\dfrac{1}{x^2+1}$. Étudier la monotonie sur $\mathbb{R}$.",
     r"$f'(x)=\dfrac{-2x}{(x^2+1)^2}$ : décrois. sur $[0;+\infty[$, crois. sur $]-\infty;0]$"),

(93, "Fonctions", 2, r"Équation tangente à $f(x)=e^x$ en $x=1$.",
     r"$y = e\cdot x - e + e = ex \Rightarrow y=ex$... Non: $y=f(1)+f'(1)(x-1)=e+e(x-1)=ex$"),

(94, "Fonctions", 3, r"$f(x)=x-\ln x$ sur $]0;+\infty[$. Minimum ?",
     r"$f'(x)=1-\dfrac{1}{x}=0 \Rightarrow x=1$. Min $f(1)=1$"),

# ─── CALCUL MENTAL RAPIDE (type automatisme pur) ────────────
(95, "Calcul rapide", 1, r"Calculer $\sqrt{48}$ sous forme $a\sqrt{b}$.",
     r"$= 4\sqrt{3}$"),

(96, "Calcul rapide", 1, r"Calculer $\ln\!\left(\dfrac{1}{e^2}\right)$",
     r"$= \ln e^{-2} = -2$"),

(97, "Calcul rapide", 1, r"Calculer $(−3)^4$",
     r"$= 81$"),

(98, "Calcul rapide", 2, r"Simplifier $\dfrac{\sqrt{75}}{\sqrt{3}}$",
     r"$= \sqrt{25} = 5$"),

(99, "Calcul rapide", 2, r"Calculer $\log_{10}(1000)$",
     r"$= 3$"),

(100,"Calcul rapide", 3, r"Calculer $\lim_{x\to 0}\dfrac{\sin x}{x}$",
     r"$= 1$ (limite fondamentale)"),
]

# ============================================================
# MISE EN PAGE PDF
# ============================================================

COLORS = {
    "Fractions":          "#534AB7",
    "Puissances":         "#185FA5",
    "Id. remarquables":   "#1D9E75",
    "Développements":     "#0F6E56",
    "Exponentielles":     "#D85A30",
    "Logarithmes":        "#993C1D",
    "Dérivées":           "#BA7517",
    "Équations":          "#A32D2D",
    "Limites":            "#3B6D11",
    "Suites":             "#534AB7",
    "Probabilités":       "#185FA5",
    "Intégrales":         "#D4537E",
    "Trigo / Complexes":  "#993556",
    "Géométrie":          "#3C3489",
    "Fonctions":          "#0F6E56",
    "Calcul rapide":      "#444441",
}

DIFF_COL  = {1: "#27500A", 2: "#633806", 3: "#791F1F"}
DIFF_BG   = {1: "#EAF3DE", 2: "#FAEEDA", 3: "#FCEBEB"}
DIFF_LBL  = {1: "facile", 2: "moyen", 3: "difficile"}

PER_PAGE = 5   # questions per page
COLS     = 2   # 2 columns

fig_w, fig_h = 8.27, 11.69   # A4 inches

output_path = "automatismes_terminale.pdf"

with PdfPages(output_path) as pdf:

    # ── Cover page ──────────────────────────────────────────
    fig, ax = plt.subplots(figsize=(fig_w, fig_h))
    ax.set_facecolor("white")
    ax.axis("off")

    # Header bar
    ax.add_patch(mpatches.FancyBboxPatch((0.03, 0.87), 0.94, 0.10,
        boxstyle="round,pad=0.01", fc="#534AB7", ec="none",
        transform=ax.transAxes, clip_on=False))

    ax.text(0.50, 0.928, "Automatismes de Calcul", fontsize=22, fontweight="bold",
            ha="center", va="center", color="white", transform=ax.transAxes,
            fontfamily="serif")
    ax.text(0.50, 0.893, "Terminale — Spécialité Mathématiques", fontsize=13,
            ha="center", va="center", color="#CECBF6", transform=ax.transAxes)

    # Subtitle block
    ax.text(0.50, 0.83, "100 questions type baccalauréat", fontsize=14,
            ha="center", color="#3C3489", transform=ax.transAxes, fontweight="bold")
    ax.text(0.50, 0.80, "Fractions · Identités remarquables · Exp/Log · Dérivées · Suites · Probabilités · Intégrales",
            fontsize=9, ha="center", color="#5F5E5A", transform=ax.transAxes)

    # Theme list
    themes_uniq = list(dict.fromkeys(q[1] for q in QUESTIONS))
    cols_th = 3
    rows_th = -(-len(themes_uniq) // cols_th)
    th_y = 0.74
    for i, th in enumerate(themes_uniq):
        col = i % cols_th
        row = i // cols_th
        xpos = 0.10 + col * 0.30
        ypos = th_y - row * 0.035
        count = sum(1 for q in QUESTIONS if q[1] == th)
        c = COLORS.get(th, "#534AB7")
        ax.add_patch(mpatches.FancyBboxPatch((xpos-0.01, ypos-0.013), 0.28, 0.030,
            boxstyle="round,pad=0.005", fc=c+"22", ec=c, lw=0.6,
            transform=ax.transAxes, clip_on=False))
        ax.text(xpos+0.005, ypos, f"{th}  ({count})", fontsize=9,
                va="center", color=c, transform=ax.transAxes, fontweight="bold")

    # Difficulty legend
    ley = 0.35
    ax.text(0.05, ley+0.03, "Niveaux de difficulté :", fontsize=10,
            color="#444441", transform=ax.transAxes, fontweight="bold")
    for d, lbl in DIFF_LBL.items():
        xd = 0.05 + (d-1)*0.20
        ax.add_patch(mpatches.FancyBboxPatch((xd, ley-0.015), 0.17, 0.028,
            boxstyle="round,pad=0.004", fc=DIFF_BG[d], ec=DIFF_COL[d], lw=0.8,
            transform=ax.transAxes, clip_on=False))
        ax.text(xd+0.085, ley, f"● {lbl}", fontsize=9, va="center",
                color=DIFF_COL[d], transform=ax.transAxes, fontweight="bold")

    # Instructions
    instr = [
        "→  Traiter chaque question sans calculatrice (sauf mention contraire)",
        "→  Les solutions sont données en bas de chaque question",
        "→  Utiliser la fiche thématique pour cibler les points faibles",
        "→  Viser 90 % de réussite avant le baccalauréat",
    ]
    for i, line in enumerate(instr):
        ax.text(0.05, 0.28 - i*0.032, line, fontsize=9.5, color="#444441",
                transform=ax.transAxes, va="top")

    ax.text(0.95, 0.02, "Fiche de révision — Automatismes", fontsize=8,
            ha="right", color="#B4B2A9", transform=ax.transAxes)

    plt.tight_layout(pad=0)
    pdf.savefig(fig, bbox_inches="tight")
    plt.close(fig)

    # ── Question pages ──────────────────────────────────────
    # 2 columns, 5 rows per page → 10 questions per page → 10 pages
    Q_PER_PAGE = 10
    Q_PER_COL  = 5

    for page_i in range(0, len(QUESTIONS), Q_PER_PAGE):
        fig = plt.figure(figsize=(fig_w, fig_h))
        fig.patch.set_facecolor("white")

        # Header
        hax = fig.add_axes([0.03, 0.955, 0.94, 0.038])
        hax.set_facecolor("#534AB7")
        hax.axis("off")
        hax.text(0.5, 0.5, f"Automatismes de Calcul — Terminale    Questions {page_i+1}–{min(page_i+Q_PER_PAGE, 100)}",
                 ha="center", va="center", color="white", fontsize=10, fontweight="bold")

        batch = QUESTIONS[page_i : page_i+Q_PER_PAGE]

        for qi, q in enumerate(batch):
            col = qi // Q_PER_COL
            row = qi %  Q_PER_COL

            x0 = 0.03 + col * 0.49
            y0 = 0.91 - row * 0.178
            w  = 0.46
            h  = 0.162

            qax = fig.add_axes([x0, y0 - h, w, h])
            qax.set_facecolor("white")
            qax.set_xlim(0, 1)
            qax.set_ylim(0, 1)
            for sp in qax.spines.values():
                sp.set_visible(False)
            qax.set_xticks([])
            qax.set_yticks([])

            # Card border
            th_color = COLORS.get(q[1], "#534AB7")
            rect = mpatches.FancyBboxPatch((0.01, 0.01), 0.97, 0.97,
                boxstyle="round,pad=0.02", fc="white",
                ec=th_color, lw=1.2, transform=qax.transAxes, clip_on=False)
            qax.add_patch(rect)

            # Top bar (theme color strip)
            strip = mpatches.FancyBboxPatch((0.01, 0.83), 0.97, 0.155,
                boxstyle="round,pad=0.01", fc=th_color+"33", ec=th_color, lw=0.8,
                transform=qax.transAxes, clip_on=False)
            qax.add_patch(strip)

            # Q number + theme
            qax.text(0.04, 0.895, f"Q{q[0]}", fontsize=9, fontweight="bold",
                     color=th_color, va="center", transform=qax.transAxes)
            qax.text(0.18, 0.895, q[1], fontsize=8.5, color=th_color,
                     va="center", transform=qax.transAxes)

            # Difficulty badge
            d = q[2]
            bx = 0.75
            bp = mpatches.FancyBboxPatch((bx, 0.84), 0.22, 0.14,
                boxstyle="round,pad=0.02", fc=DIFF_BG[d], ec=DIFF_COL[d], lw=0.6,
                transform=qax.transAxes, clip_on=False)
            qax.add_patch(bp)
            qax.text(bx+0.11, 0.905, DIFF_LBL[d], fontsize=7.5, fontweight="bold",
                     color=DIFF_COL[d], va="center", ha="center", transform=qax.transAxes)

            # Question text
            try:
                qax.text(0.05, 0.60, q[3], fontsize=9.5,
                         va="center", transform=qax.transAxes,
                         wrap=False)
            except Exception:
                qax.text(0.05, 0.60, q[3], fontsize=9,
                         va="center", transform=qax.transAxes)

            # Separator
            qax.axhline(y=0.28, xmin=0.03, xmax=0.97, color="#D3D1C7", lw=0.6)

            # Solution
            qax.text(0.04, 0.22, "Solution :", fontsize=7.5, color="#888780",
                     va="center", transform=qax.transAxes, fontstyle="italic")
            try:
                qax.text(0.04, 0.10, q[4], fontsize=8.5, color="#3C3489",
                         va="center", transform=qax.transAxes)
            except Exception:
                qax.text(0.04, 0.10, q[4], fontsize=8, color="#3C3289",
                         va="center", transform=qax.transAxes)

        # Footer
        fax = fig.add_axes([0.03, 0.01, 0.94, 0.02])
        fax.axis("off")
        fax.text(0.5, 0.5, f"Page {page_i//Q_PER_PAGE + 2} / {len(QUESTIONS)//Q_PER_PAGE + 1}  —  Automatismes Terminale",
                 ha="center", va="center", fontsize=7.5, color="#B4B2A9")

        pdf.savefig(fig, bbox_inches="tight")
        plt.close(fig)

print(f"PDF généré : {output_path}")