{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fnil\fcharset0 HelveticaNeue;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\deftab560
\pard\pardeftab560\slleading20\partightenfactor0

\f0\fs26 \cf0 # Exercise 1: largest of two numbers (with equal case)\
a = float(input("Enter the first number (A): "))   # read A as a number (accepts decimals)\
b = float(input("Enter the second number (B): "))  # read B as a number\
\
# Compare the two numbers and print which is largest or if they are equal\
if a > b:\
    print("The largest number is", a)\
elif b > a:\
    print("The largest number is", b)\
else:\
    print("Both numbers are equal:", a)}