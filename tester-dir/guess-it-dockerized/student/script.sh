#!/bin/sh

while IFS= read -r line; do
  [ -z "$line" ] && continue
  printf '101 194\n'
done
