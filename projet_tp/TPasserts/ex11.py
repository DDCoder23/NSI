import pytest
def zones_influence(N, M1, M2):
    if not (0 < M1 < M2 < N):
        raise ValueError("Il faut vérifier 0 < M1 < M2 < N")
    milieu = (M1 + M2) / 2
    zone_m1 = (0, milieu)
    zone_m2 = (milieu, N)
    return zone_m1, zone_m2
@pytest.mark.parametrize(
    "N, M1, M2, attendu_m1, attendu_m2",
    [
        (100, 20, 60, (0, 40.0), (40.0, 100)),   # Milieu entier : 40.0
        (100, 20, 51, (0, 35.5), (35.5, 100)),   # Milieu décimal : 35.5
        (10, 1, 9, (0, 5.0), (5.0, 10)),         # Marchands proches des bords
    ],
)
def test_zones_influence(N, M1, M2, attendu_m1, attendu_m2):
    z1, z2 = zones_influence(N, M1, M2)
    assert z1 == pytest.approx(attendu_m1)
    assert z2 == pytest.approx(attendu_m2)


def test_longueur_totale_couverte():
    N, M1, M2 = 250, 30, 185
    z1, z2 = zones_influence(N, M1, M2)
    # Les deux zones doivent être contiguës et couvrir [0, N]
    assert z1[0] == 0
    assert z1[1] == pytest.approx(z2[0])
    assert z2[1] == N


@pytest.mark.parametrize(
    "N, M1, M2",
    [
        (100, 0, 50),    # M1 == 0
        (100, 60, 40),   # M1 > M2
        (100, 40, 100),  # M2 == N
        (100, 40, 120),  # M2 > N
    ],
)
def test_contraintes_invalides(N, M1, M2):
    with pytest.raises(ValueError):
        zones_influence(N, M1, M2)
