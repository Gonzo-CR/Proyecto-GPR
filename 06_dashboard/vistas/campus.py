from data import read_annual_campus, read_monthly_data
from paginas.exploracion import campuses

campuses(read_monthly_data()[0], read_annual_campus())
