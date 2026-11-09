from pandas.errors import ParserError

from data import read_enrollment
from paginas.exploracion import enrollment

try:
    data = read_enrollment()
except (OSError, ValueError, KeyError, ParserError):
    data = None

enrollment(data)
