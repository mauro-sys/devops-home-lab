#!/bin/bash
if curl -sf localhost/health > /dev/null && curl -sf localhost/menu > /dev/null; then
    echo "App is OK"
else
    echo "App is BROKEN"; exit 1
fi
