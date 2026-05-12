import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# ================= INPUT VARIABLES ================= #

stock = ctrl.Antecedent(
    np.arange(0, 501, 1),
    'stock'
)

demand = ctrl.Antecedent(
    np.arange(0, 1001, 1),
    'demand'
)

delay = ctrl.Antecedent(
    np.arange(0, 31, 1),
    'delay'
)

# ================= OUTPUT VARIABLE ================= #

priority = ctrl.Consequent(
    np.arange(0, 101, 1),
    'priority'
)

# ================= MEMBERSHIP FUNCTIONS ================= #

# STOCK
stock['low'] = fuzz.trimf(
    stock.universe,
    [0, 0, 200]
)

stock['medium'] = fuzz.trimf(
    stock.universe,
    [100, 250, 400]
)

stock['high'] = fuzz.trimf(
    stock.universe,
    [300, 500, 500]
)

# DEMAND
demand['low'] = fuzz.trimf(
    demand.universe,
    [0, 0, 400]
)

demand['medium'] = fuzz.trimf(
    demand.universe,
    [300, 500, 700]
)

demand['high'] = fuzz.trimf(
    demand.universe,
    [600, 1000, 1000]
)

# DELAY
delay['low'] = fuzz.trimf(
    delay.universe,
    [0, 0, 10]
)

delay['medium'] = fuzz.trimf(
    delay.universe,
    [5, 15, 25]
)

delay['high'] = fuzz.trimf(
    delay.universe,
    [20, 30, 30]
)

# PRIORITY
priority['low'] = fuzz.trimf(
    priority.universe,
    [0, 0, 40]
)

priority['medium'] = fuzz.trimf(
    priority.universe,
    [30, 50, 70]
)

priority['high'] = fuzz.trimf(
    priority.universe,
    [60, 100, 100]
)

# ================= RULES ================= #

rule1 = ctrl.Rule(
    stock['low'] & demand['high'],
    priority['high']
)

rule2 = ctrl.Rule(
    stock['low'] & delay['high'],
    priority['high']
)

rule3 = ctrl.Rule(
    demand['high'] & delay['high'],
    priority['high']
)

rule4 = ctrl.Rule(
    stock['medium'] & demand['high'],
    priority['high']
)

rule5 = ctrl.Rule(
    stock['medium'] & demand['medium'],
    priority['medium']
)

rule6 = ctrl.Rule(
    stock['high'] & demand['high'],
    priority['medium']
)

rule7 = ctrl.Rule(
    stock['high'] & demand['low'],
    priority['low']
)

rule8 = ctrl.Rule(
    stock['high'] & delay['low'],
    priority['low']
)

rule9 = ctrl.Rule(
    stock['medium'] & delay['medium'],
    priority['medium']
)

rule10 = ctrl.Rule(
    stock['low'] & demand['medium'],
    priority['high']
)

# ================= CONTROL SYSTEM ================= #

priority_ctrl = ctrl.ControlSystem([
    rule1,
    rule2,
    rule3,
    rule4,
    rule5,
    rule6,
    rule7,
    rule8,
    rule9,
    rule10
])

# ================= MAIN FUNCTION ================= #

def calculate_priority(
    stock_value,
    demand_value,
    delay_value
):

    simulation = ctrl.ControlSystemSimulation(
        priority_ctrl
    )

    simulation.input['stock'] = stock_value
    simulation.input['demand'] = demand_value
    simulation.input['delay'] = delay_value

    simulation.compute()

    output = simulation.output.get(
        'priority',
        50
    )

    return round(output, 2)