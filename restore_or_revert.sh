#!/bin/bash
# Attempt to run nuget restore in the current directory. If it fails,
# revert all changes in the working tree.

nuget restore .
status=$?
if [ $status -ne 0 ]; then
  echo "nuget restore failed with exit code $status. Reverting changes."
  git checkout -- .
  exit $status
fi
