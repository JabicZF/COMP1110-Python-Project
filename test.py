def test_CarDetails():

    km_per_liter, miles_per_galon, fuel_cost = CarDetails(350,28,1.75)
    assert km_per_liter == 350 /28
    assert miles_per_galon == (350 /28) * 2.3521
    assert fuel_cost == 28 * 1.75


                                                        