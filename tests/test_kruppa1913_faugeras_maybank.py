"""Recompute the decic on pp. 20–21 of Faugeras and Maybank, INRIA RR-1157 (1990)."""

import pytest
from sympy import Matrix, Poly, Rational, diag, sign, symbols

from classics_sim.kruppa1913 import third_base_point
from classics_sim.kruppa1913.equations import conics, eq6a, eq6b, minors, sigma


def _frame(points):
    # The fourth point fixes the column scales of the triangle matrix (Eq. 20).
    a, b, c, d, e = map(Matrix, points)
    h = Matrix.hstack(a, b, c)
    h = h * diag(*(h.inv() * d))
    return h.inv() * d, h.inv() * e, minors(h.T * h)


@pytest.mark.claim("K8")
def test_faugeras_maybank_table_1():
    d, e, k = _frame([(1000, 2000, 1000), (1414, -1414, 1414), (-1732, 0, 1732),
                      (2000, 1000, 3000), (-1000, -1000, 2000)])
    dp, ep, kp = _frame([(1100, 1900, 900), (1314, -1514, 1314), (-1832, 100, 1632),
                         (-1100, -900, 1900), (2100, 1100, 2900)])
    x, y, z = u = symbols("x y z")
    up = sigma(d, e, dp, ep, u)

    def form(f):
        return Poly(f, z, x, y, domain="QQ").clear_denoms(convert=True)[1].primitive()[1]

    a, b = form(eq6a(k, kp, u, up)), form(eq6b(k, kp, u, up))
    c, cp = form(conics(k, u)[2]), form(conics(kp, up)[2])
    assert c.as_expr() == z**2
    # Section 6.2 projects from c. One order is already gone, leaving 35.
    r = a.resultant(b)
    assert r.total_degree() == 35
    tangent = a.as_expr().coeff(z, 5)
    assert Poly(tangent, x, y).monic() == Poly(b.as_expr().coeff(z, 5), x, y).monic()
    p = third_base_point(d, e, dp, ep)
    bases = (x - y) * (e[0]*x - e[1]*y) * (p[1]*x - p[0]*y)
    other = c.resultant(cp).exquo(Poly(x*y, x, y))
    removed = Poly((x*y)**3 * bases**4 * other.as_expr() * tangent, x, y, domain="QQ")
    quotient = r.set_domain("QQ").exquo(removed)
    decic = Poly(quotient.as_expr().subs(y, 1), x, domain="QQ")
    decic = decic.monic().clear_denoms(convert=True)[1].primitive()[1]
    # Coefficients on pp. 20–21, in ascending powers of x = u1/u2.
    # The printed polynomial has negative leading coefficient.
    printed = [
        -14498440799382031552996164385823829445312901164585110982089724065259581626379,
        184691377803329029347748808309849217411128727619802792461137606190158844207633,
        1684333277242284457324151473311925152563541433777632963271483194648714284047009,
        -24427098149339043141459891722203904911600557159986882512793434428682338733253738,
        63397105152646554594325265942738311478943744974390668059471392570469189409708382,
        -66151900614213127592772967699668516337828354201756170648550776930882551225154496,
        29828529069911862072961630690477591478744475395915921663681143920847921768444928,
        -3904560778519106865353130510371494328962126741245973466076501192834224843200512,
        -808621896460637264694457561633024483115106410882501572723905296052700194564096,
        229346556720403191339947215738208465290131961576188304798361255541787487305728,
        -13141657256468899620669682070871427278101139616988962559826955187185776721920,
    ]
    assert (-decic).all_coeffs()[::-1] == printed
    samples = [-6, -1, 0, Rational(1, 10), Rational(1, 2), 1, Rational(6, 5), 2, 4, 6, 11]
    assert [sign(decic.set_domain("QQ").eval(t)) for t in samples] == [1, -1] * 5 + [1]
