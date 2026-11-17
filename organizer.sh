#!/bin/bash

if [ -d grades.csv ]; then
    echo "Error: grades.csv is a directory, not a file."
    exit 1
fi

if [ ! -f grades.csv ]; then
    echo "Error: grades.csv was not found in the current directory."
    exit 1
fi

if [ ! -d archive ]; then
    mkdir archive
    if [ $? -ne 0 ]; then
        echo "Error: Could not create the archive directory."
        exit 1
    fi
fi

timestamp=$(date +%Y%m%d-%H%M%S)
archived="grades_${timestamp}.csv"

if [ -e "archive/${archived}" ]; then
    echo "Error: archive/${archived} already exists."
    exit 1
fi

mv grades.csv "archive/${archived}"
if [ $? -ne 0 ]; then
    echo "Error: Could not move grades.csv into archive/${archived}."
    exit 1
fi

touch grades.csv
if [ $? -ne 0 ]; then
    echo "Error: Could not create a new grades.csv."
    exit 1
fi

echo "${timestamp} | original: grades.csv | archived: archive/${archived}" >> organizer.log
echo "Archived grades.csv as archive/${archived} and created a new empty grades.csv."
