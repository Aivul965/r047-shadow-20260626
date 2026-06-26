all:
	./scripts/deploy.sh
	python3 scripts/release_validator.py
