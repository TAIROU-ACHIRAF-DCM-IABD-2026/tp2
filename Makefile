SHELL := /bin/bash



venv:
	python -m venv .venv
	@echo "Virtual environment created. Activate with: source .venv/bin/activate"

install: venv
	.venv/bin/pip install -r requirements.txt

demo:
	.venv/bin/python demo.py

test:
	.venv/bin/python -m unittest test_version.py

build:
	.venv/bin/pyinstaller --onefile --name semver-demo demo.py

clean:
	rm -rf build dist *.spec .venv __pycache__ *.pyc

before_bump:
	echo "Before bumping the version"
	git config user.name "GitLab CI"
	git config user.email "ci@gitlab.com"