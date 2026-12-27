from sentinel import main


def test_main_says_hello(capsys):
    main()
    assert "sentinel" in capsys.readouterr().out
