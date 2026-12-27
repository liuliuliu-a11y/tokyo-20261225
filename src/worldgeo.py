"""Local metres around Tokyo Station, +X east, +Y north. For the film, not survey use."""
from pathlib import Path
import math
import numpy as np
import json
P=Path(__file__).resolve().parents[1]
A=P/'assets'; W=A/'world';W.mkdir(exist_ok=True)
LON,LAT=139.77,35.68
R=6378137*math.cos(math.radians(LAT))
X0=math.radians(LON)
Y0=math.asinh(math.tan(math.radians(LAT)))
def xy(lon,lat):
 return R*(math.radians(lon)-X0),R*(math.asinh(math.tan(math.radians(lat)))-Y0)
def xym(lon,lat):return (np.radians(lon)-X0)*R,(np.arcsinh(np.tan(np.radians(lat)))-Y0)*R
def tile(x,y,z=13):
 return R*((x/2**z*2-1)*math.pi-X0),R*((1-y/2**z*2)*math.pi-Y0)
def geocoord(x,y):return np.degrees(X0+x/R),np.degrees(np.arctan(np.sinh(Y0+y/R)))
ST=xy(139.81070,35.710065)
TT=xy(139.74544,35.65859)
KM=xy(139.79632,35.71065)
PG=xy(139.79524,35.71419)
def xz(a,z):return (*a,z)
def world(p,theta,x,y,z=0):
 c=math.cos(theta);s=math.sin(theta)
 return p[0]+c*x-s*y,p[1]+s*x+c*y,z
if __name__=='__main__':print(ST,TT,KM,PG)
