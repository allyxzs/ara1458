.PHONY: build test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1458 demo
grafico:
	./bin/ara1458 grafico assets/grafico.svg
serve:
	./bin/ara1458 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1458 grafico /tmp/ara1458-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1458-grafico-check.svg
	./bin/ara1458 demo > /dev/null
	./bin/ara1458 classify exemplo/flares.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
