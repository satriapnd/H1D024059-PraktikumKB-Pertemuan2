import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kecepatan_kipas = ctrl.Consequent(np.arange(0, 101, 1), 'kecepatan_kipas')

suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 20])
suhu['sejuk'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trimf(suhu.universe, [30, 40, 40])

kelembapan['kering'] = fuzz.trimf(kelembapan.universe, [0, 0, 50])
kelembapan['lembap'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['basah'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])

kecepatan_kipas['lambat'] = fuzz.trimf(kecepatan_kipas.universe, [0, 0, 50])
kecepatan_kipas['sedang'] = fuzz.trimf(kecepatan_kipas.universe, [30, 50, 70])
kecepatan_kipas['cepat'] = fuzz.trimf(kecepatan_kipas.universe, [60, 100, 100])

rule1 = ctrl.Rule(suhu['dingin'] & kelembapan['basah'], kecepatan_kipas['lambat'])
rule2 = ctrl.Rule(suhu['sejuk'], kecepatan_kipas['sedang'])
rule3 = ctrl.Rule(suhu['panas'] | kelembapan['kering'], kecepatan_kipas['cepat'])

kipas_ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
simulasi_kipas = ctrl.ControlSystemSimulation(kipas_ctrl)

val_suhu = 32
val_kelembapan = 40
simulasi_kipas.input['suhu'] = val_suhu
simulasi_kipas.input['kelembapan'] = val_kelembapan
simulasi_kipas.compute()

suhu.view()
plt.title('Himpunan Fuzzy: Suhu')

kelembapan.view()
plt.title('Himpunan Fuzzy: Kelembapan')

kecepatan_kipas.view(sim=simulasi_kipas)
plt.title('Hasil Defuzzifikasi Kecepatan Kipas')

print(f"Kecepatan Kipas: {simulasi_kipas.output['kecepatan_kipas']:.2f}")


plt.show()