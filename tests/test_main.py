import runpy


def test_main(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "y")

    runpy.run_module("src.main", run_name="__main__")

    output = capsys.readouterr().out

    assert "Samsung Galaxy S23 Ultra" in output
    assert "Цена не должна быть нулевая или отрицательная" in output
    assert output.splitlines()[-1] == "800"
