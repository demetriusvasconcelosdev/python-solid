# Aplicação de Princípios SOLID

Extend invoice pricing rules without modifying the checkout service.

## Run locally

Execute `python check.py` with Python 3.12.

Original SOLID exercise illustrating single responsibility and open/closed design with a custom invoice example.

## Project structure

The pricing package defines an adjustment protocol and independent discount strategies. The checkout function consumes the protocol.

## Verification

Run `python check.py`.
