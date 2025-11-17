import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Universos
H = ctrl.Antecedent(np.linspace(100, 210, 1001), 'altura')
W = ctrl.Antecedent(np.linspace(5, 180, 1001), 'peso')
A = ctrl.Antecedent(np.linspace(0, 100, 1001), 'edad')
D = ctrl.Consequent(np.linspace(0, 100, 1001), 'dosis')
V = ctrl.Consequent(np.linspace(50, 600, 1101), 'agua')

# Membresías Altura
H['corto'] = fuzz.trapmf(H.universe, [100, 100, 140, 160])
H['medio'] = fuzz.trimf(H.universe, [150, 170, 185])
H['alto']  = fuzz.trapmf(H.universe, [175, 190, 210, 210])

# Membresías Peso
W['bajo']  = fuzz.trapmf(W.universe, [5, 5, 50, 65])
W['medio'] = fuzz.trimf(W.universe, [60, 80, 100])
W['alto']  = fuzz.trapmf(W.universe, [95, 120, 180, 180])

# Membresías Edad
A['niño']   = fuzz.trapmf(A.universe, [0, 0, 12, 18])
A['adulto'] = fuzz.trimf(A.universe, [16, 35, 60])
A['mayor']  = fuzz.trapmf(A.universe, [55, 65, 90, 100])

# Membresías Dosis
D['minima'] = fuzz.trapmf(D.universe, [0, 0, 10, 25])
D['baja']   = fuzz.trimf(D.universe, [20, 35, 50])
D['media']  = fuzz.trimf(D.universe, [45, 60, 75])
D['alta']   = fuzz.trapmf(D.universe, [70, 85, 100, 100])

# Membresías Agua
V['baja']   = fuzz.trapmf(V.universe, [50, 50, 100, 180])
V['media']  = fuzz.trimf(V.universe, [160, 240, 320])
V['alta']   = fuzz.trapmf(V.universe, [300, 420, 600, 600])

# Reglas
R1 = ctrl.Rule(A['niño'], consequent=(D['minima'] & V['media']))
R2 = ctrl.Rule(A['mayor'], consequent=(D['baja'] & V['alta']))
R3 = ctrl.Rule(W['medio'], V['media'])
R4 = ctrl.Rule(A['adulto'] & H['alto'] & W['alto'], consequent=(D['alta'] & V['media']))
R5 = ctrl.Rule(A['mayor'] & W['alto'], consequent=(D['media'] & V['alta']))
R6 = ctrl.Rule(H['corto'] & W['bajo'], consequent=(D['baja'] & V['baja']))
R7 = ctrl.Rule(A['adulto'] & W['medio'], consequent=(D['media'] & V['media']))
R8 = ctrl.Rule(A['adulto'] & H['alto'] & W['alto'], V['media'])  # evitar agua 'alta' por dilución

# Sistema y simulación
system = ctrl.ControlSystem([R1,R2,R3,R4,R5,R6,R7,R8])
sim = ctrl.ControlSystemSimulation(system)

# Ejemplo
sim.input['altura'] = 175
sim.input['peso']   = 82
sim.input['edad']   = 68
sim.compute()

print("Dosis (unidades):", round(sim.output['dosis'], 2))
print("Agua (ml):", round(sim.output['agua'], 2))
