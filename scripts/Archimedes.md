# Why 153 and 780? An exact test of Archimedes' arithmetic

Archimedes' *Measurement of a Circle*, Proposition 3, uses

\[
 265/153 < \sqrt{3} < 1351/780
\]

to prove \(223/71<\pi<22/7\). The surviving text supplies no recipe for choosing these two starting fractions. A simple way to produce both, discussed by Heath, is to bracket \(15\sqrt3=\sqrt{26^2-1}\) between \(26-1/51\) and \(26-1/52\) and divide by 15.

Here we ask a different question. How small could the initial denominators have been while following the rounding and reduction pattern in the 96-gon calculation? The answer depends on the rules. The following conditional optima refer to the specified arithmetic model. They do not identify an ancient algorithm or establish priority.

## From the polygons to arithmetic

For \(H(z)=z+\sqrt{1+z^2}\), the half-angle identity gives \(H(\cot\theta)=\cot(\theta/2)\). Start with \(v_0=2+p/q\) approximating \(\cot(\pi/12)=2+\sqrt3\), and apply \(H\) three times to reach the 96-gon. With a lower approximation and downward roundings, \(\pi<96/v_3\) by the circumscribed polygon. With an upper approximation and upward roundings, \(\pi>96/\sqrt{1+v_3^2}\) by the inscribed polygon.

All inequalities below are strict. At a step with \(v=a/b\), rounding the scaled radical means replacing \(\sqrt{a^2+b^2}\) by \(c/d\), so the next ratio is \((ad+c)/(bd)\). The limit on \(d\) governs the fractional part of the radical at that step.

## Outer polygon

Keep the original scale \(q\) throughout, just as in the reported calculation. Round each added radical down in eighths.

**Result.** The least possible \(q\) proving \(\pi<22/7\) is 153, with \(p=265\). At that minimum all three eighth-grid choices are forced. The minimum initial denominator is unchanged even if each added radical may independently use any denominator from 1 through 14.

**Proof.** The function \(H\) is increasing, with inverse \(J(z)=(z-1/z)/2\) for \(z>1\). Even an exact calculation requires

\[
 J^3(96\cdot7/22)-2 < p/q <\sqrt3 ,
\]

where the superscript denotes composition. Through \(q=153\), the only candidate pairs are \((168,97),(239,138),(265,153)\). For each \(q\) the lower cutoff is rational, and \(p\le\lfloor\sqrt{3q^2}\rfloor\). Taking the largest permitted downward rounding maximizes the next value and every subsequent maximum by monotonicity.

| Starting fraction | Maximum final numerator in eighths | Maximum with each \(d\le14\) |
| --- | ---: | ---: |
| \(168/97\) | \(23701/8\) | \(308141/104\) |
| \(239/138\) | \(4215\) | \(505829/120\) |
| \(265/153\) | \(9347/2\) | \(2551795/546\) |

Only the last row exceeds \(96q\cdot7/22\) in either column. In eighths the added terms are \(591+1/8,\ 1172+1/8,\ 2339+1/4\). Reducing any one loses at least \(1/8\) in the final numerator, enough to miss the target. The robustness threshold is sharp. Allowing \(d=15\) lets \(168/97\) succeed with added terms \(4872/13,5945/8,22246/15\).

## Inner polygon

Start from a reduced upper approximation \(p/q>\sqrt3\). In each of the first two steps round the scaled radical up, then reduce the new ratio completely. Require the reduced denominator to shrink strictly on both steps, reflecting Archimedes' changes from 780 to 240 to 66. Allow even exact arithmetic thereafter. We compare chains by minimizing the initial denominator first, then the next and then the third.

**Result.** Allow \(d_1\le8\) and \(d_2\le32\), which include the recorded 4 and 11. The unique minimizing chain proving \(\pi>223/71\) is

\[
 \frac{1351}{780}\quad\longrightarrow\quad
 v_1=\frac{1823}{240}\quad\longrightarrow\quad
 v_2=\frac{1007}{66}.
\]

The first entry here is the seed for \(\sqrt3\). The arithmetic starts at \(v_0=2+1351/780\).

**Proof.** Put \(C=96\cdot71/223\). After two steps \(x=v_2\) must satisfy \(1+H(x)^2<C^2\). Equivalently \(B=C^2/2-1-x^2>0\) and \(B^2>x^2(1+x^2)\). The rational \(M=7629/500\) fails this test. Thus any survivor has \(v_2<M,\ v_1<J(M),\ p/q<J(J(M))-2\). There are only 44 reduced upper seeds through \(q=780\) in that interval.

For each step from \(a/b\) with limit \(L\), take all \(d\) in the permitted range and all integers \(k\) satisfying

\[
 ad+\lfloor\sqrt{d^2(a^2+b^2)}\rfloor+1 \ \le k < Lbd .
\]

Reduce \(k/(bd)\) and retain only denominators smaller than \(b\). Applying this with \(L=J(M)\), then \(L=M\), and checking the exact finish condition above gives the following complete list for \(q\le780\).

| Seed | \(v_1\) | Permissible \(v_2\) values |
| --- | --- | --- |
| \(1351/780\) | \(1823/240\) | \(2075/136,\ 1007/66,\ 3433/225,\ 1953/128,\ 2899/190\) |

The smallest third denominator is 66. The recorded finish also works with finite arithmetic. Square both sides to verify

\[
 \sqrt{1007^2+66^2}<1009+1/6,\quad
 \sqrt{(2016+1/6)^2+66^2}<2017+1/4<66C.
\]

**The cutoffs matter.** Allowing ninths in just the first step lowers the optimal initial denominator from 780 to 209. In fact \(362^2-3\cdot209^2=1\), and

\[
 \frac{780+7268/9}{209}=\frac{752}{99},\qquad
 \frac{752+1517/2}{99}=\frac{1007}{66}.
\]

This returns to Archimedes' final two calculations exactly. Keeping \(d_1\le8\) but allowing \(d_2=33\) instead yields a minimum of 657 through \(1138/657,\ 1109/146,\ 1007/66\). Thus neither bound on the permitted fractional denominators can be raised independently while preserving the same optimum.

## Verification and sources

Run the included Python file verify_archimedes.py with Python 3.9 or later. It uses integer square roots and rational arithmetic. The comparison cutoffs and enumeration limits all follow from the inequalities above. The supplied transcript is archimedes_checks.txt.

- Archimedes, [*Measurement of a Circle*, Proposition 3](https://tonywilliams1990.github.io/great_works/Archimedes/The_Works_of_Archimedes.pdf), in T. L. Heath's edition of *The Works of Archimedes*, pp. 93–98, including the editorial distinction between the surviving steps and interpolated explanations.
- T. L. Heath, [*A History of Greek Mathematics*, vol. II](https://www.ms.uky.edu/~sohum/ma330/files/HeathVolII.pdf#page=69), pp. 51–55. The square-root construction in the opening paragraph is given on p. 52.
- E. B. Davies, [*Archimedes' calculations of square roots*](https://nms.kcl.ac.uk/brian.davies/web_page/PDFfiles/209.pdf), for other approaches.
