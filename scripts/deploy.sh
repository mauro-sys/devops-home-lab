#!/bin/bash
NEW="/home/ms/lab/app/orders_app.py"
LIVE="/opt/orders-app/orders_app.py"

if ! python3 -m py_compile "$NEW"; then
	echo "Syntax error, nothing deployed"
	exit 1
fi

echo "Syntax OK"
