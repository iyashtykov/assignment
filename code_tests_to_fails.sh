#!/bin/bash
# Replaces code_tests with the failing versions. One way: create the project again to undo.
set -e
cd /home/codio/workspace

if [ ! -d code_tests_fails ]; then
  echo "code_tests_fails not found: already done, or this is a student project"
  exit 1
fi

# Move, not copy: the JUnit check compiles every .java file, duplicate classes break it
mv code_tests/javafolder code_tests_fails/javafolder
sed -i 's/x1 + y1/x1 - y1/' code_tests_fails/javafolder/Calc.java
echo "//comment" >> code_tests_fails/javafolder/JavaClassStyleOk1.java

mv code_tests code_tests_passed
mv code_tests_fails code_tests
