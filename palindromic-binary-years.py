# -*- coding: utf-8 -*-
"""
Created on Sat Jan  3 10:03:01 2015

@author: jesus
"""
# Migrado a Python 3 el 2026-12-02.
# Cambios respecto a la versión anterior (Python 2):
#   - print 'texto'            -> print('texto')
#   - print '%s: %s' % (a, b)  -> print('%s: %s' % (a, b))
# El resto de la lógica (rango, bin(), comparación con [::-1]) no se ha tocado.
print('Años binariamente palindrómicos')
for num in range(1800,2500):
    cadenabin=bin(num)[2:]
    if cadenabin==cadenabin[::-1]:
        print('%s: %s'%(num,cadenabin))
