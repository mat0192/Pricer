import config
import numpy as np 
def calcul_coupon(prix):
  if prix>= config.Barriere_coupon:
    return(capital_investi*config.coupon)
else 
  return(capital_investi)
