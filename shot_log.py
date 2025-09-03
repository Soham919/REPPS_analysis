import numpy as np
import pandas as pd
from dataclasses import dataclass
from datetime import date

@dataclass
class Shot:
    date = date
    shot_scan = str
    test_scan = str
    energy = float
    spot = float
    density = float
    l_channel = float

shots = pd.DataFrame([
    {"date":"07/01","shot_scan":4,"test_scan":2,"dens":5,"l_channel":20,"energy":47.5}
    {"date":"07/01","shot_scan":9,"test_scan":8,"dens":5,"l_channel":100,"energy":47.5}
    {"date":"07/01","shot_scan":10,"test_scan":8,"dens":5,"l_channel":20,"energy":47.5}
    {"date":"07/01","shot_scan":10,"test_scan":8,"dens":5,"l_channel":20,"energy":47.5}
    ])

