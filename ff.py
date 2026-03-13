def check_type(x):
    mass = [1, 3,5,"д","r"]
    massiv_1 = []
    massiv_2 = []
    mass3 = []
    mass3.append(x)
    for i in mass3:
        if type(i) == str:
            massiv_1.append(i)
        else:
            massiv_2.append(i)

    print(*massiv_1)
    print(*massiv_2)

    return massiv_1, massiv_2

def test_som():
    assert check_type(1)[1] == [1]
    assert check_type("д")[0] == ["д"]
    assert check_type(2)[1] == [2]
    assert check_type("l")[0] == ["l"]
    assert check_type(3)[1] == [3]
