# Aplicação de Princípios SOLID

Extend invoice pricing rules without modifying the checkout service.

## Run locally

Execute `python check.py` with Python 3.12.

Original SOLID exercise illustrating single responsibility and open/closed design with a custom invoice example.

## Project structure

The pricing package defines an adjustment protocol and independent discount strategies. The checkout function consumes the protocol.

## Verification

Run `python check.py`.

<!-- fluxo -->
## Exemplo de execução

O exemplo parte de duas unidades de 100. O desconto de 10% reduz o subtotal a 180 e o cupom de 20 leva o total a 160. O segundo teste verifica que o cupom não gera um valor negativo.

![Verificação do cálculo e total após descontos](docs/fluxo/1.png)
<!-- /fluxo -->
