install:
	python -m pip install --upgrade pip &&\
		python -m pip install -r requirements.txt

test:
	python -m pytest -vvv --cov=. --cov-config=.coveragerc

debug:
	python -m pytest -vv --pdb	#Debugger is invoked

format:
	black ./scripts/*.py

lint:
	pylint --disable=R,C ./scripts/*.py

all: install lint test format
