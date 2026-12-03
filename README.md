# PyJen010

Simple Python addition program with a Jenkins CI/CD pipeline.

## Run

```
python calculator.py
```

## Test

```
python -m unittest -v test_calculator.py
```

## Jenkins Pipeline

- Build: compile Python files
- Test: run unit tests
- Deploy: copy program to C:\deploy\PyJen010 and run it

The pipeline runs automatically when code is pushed to GitHub (GitHub webhook).

