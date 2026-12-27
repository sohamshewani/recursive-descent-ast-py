all:
	make parser_test
	make vm_test

targets: all

test_parser: tests/test_parser.py
	@python3 -m unittest discover -s tests/
	@echo 'Parser Tests Passed'

test_vm: tests/test_vm.py
	@python3 -m unittest discover -s tests/
	@echo 'VM Tests Passed'

test_runner: $(wildcard tests/*_test.py)
	$(MAKE) test_parser vm_test
