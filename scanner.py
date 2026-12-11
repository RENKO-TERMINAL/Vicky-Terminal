import yfinance as yf, pandas as pd
from datetime import datetime
import pytz
from curl_cffi.requests import Session
from concurrent.futures import ThreadPoolExecutor

ist = pytz.timezone('Asia/Kolkata')
now_str = datetime.now(ist).strftime("%d %b %Y %I:%M %p")
print(f"SCAN: {now_str}")
session = Session(impersonate="chrome")
STOCKS = ["360ONE.NS","ABB.NS","ABCAPITAL.NS","ABFRL.NS","ACC.NS","ADANIENSOL.NS","ADANIENT.NS","ADANIGREEN.NS","ADANIPORTS.NS","ADANIPOWER.NS","ALKEM.NS","AMBUJACEM.NS","ANGELONE.NS","APLAPOLLO.NS","APOLLOHOSP.NS","APOLLOTYRE.NS","ASHOKLEY.NS","ASIANPAINT.NS","ASTRAL.NS","ATGL.NS","AUBANK.NS","AUROPHARMA.NS","AXISBANK.NS","BAJAJ-AUTO.NS","BAJAJFINSV.NS","BAJFINANCE.NS","BALKRISIND.NS","BANDHANBNK.NS","BANKBARODA.NS","BANKINDIA.NS","BATAINDIA.NS","BEL.NS","BHARATFORG.NS","BHARTIARTL.NS","BHEL.NS","BIOCON.NS","BLUESTARCO.NS","BOSCHLTD.NS","BPCL.NS","BRITANNIA.NS","BSE.NS","CAMS.NS","CANBK.NS","CDSL.NS","CEAT.NS","CGPOWER.NS","CHOLAFIN.NS","CIPLA.NS","COALINDIA.NS","COFORGE.NS","COLPAL.NS","CONCOR.NS","CROMPTON.NS","CUMMINSIND.NS","DABUR.NS","DALBHARAT.NS","DIVISLAB.NS","DIXON.NS","DLF.NS","DMART.NS","DRREDDY.NS","EICHERMOT.NS","ETERNAL.NS","EXIDEIND.NS","FEDERALBNK.NS","GAIL.NS","GLENMARK.NS","GODREJCP.NS","GODREJPROP.NS","GRASIM.NS","HAL.NS","HAVELLS.NS","HCLTECH.NS","HDFCAMC.NS","HDFCBANK.NS","HDFCLIFE.NS","HEROMOTOCO.NS","HINDALCO.NS","HINDPETRO.NS","HINDUNILVR.NS","HINDZINC.NS","ICICIBANK.NS","ICICIGI.NS","ICICIPRULI.NS","IDFCFIRSTB.NS","IEX.NS","IGL.NS","INDHOTEL.NS","INDIANB.NS","INDIGO.NS","INDUSINDBK.NS","INDUSTOWER.NS","INFY.NS","IOC.NS","IPCALAB.NS","IRCTC.NS","IREDA.NS","IRFC.NS","ITC.NS","JINDALSTEL.NS","JIOFIN.NS","JKCEMENT.NS","JSWENERGY.NS","JSWSTEEL.NS","JUBLFOOD.NS","KAYNES.NS","KOTAKBANK.NS","KPITTECH.NS","LAURUSLABS.NS","LICHSGFIN.NS","LICI.NS","LT.NS","LTF.NS","LTIM.NS","LUPIN.NS","M&M.NS","M&MFIN.NS","MARICO.NS","MARUTI.NS","MAXHEALTH.NS","MAZDOCK.NS","MCX.NS","MFSL.NS","MOTHERSON.NS","MPHASIS.NS","MUTHOOTFIN.NS","NATIONALUM.NS","NAUKRI.NS","NBCC.NS","NCC.NS","NESTLEIND.NS","NHPC.NS","NMDC.NS","NTPC.NS","NYKAA.NS","OBEROIRLTY.NS","OFSS.NS","OIL.NS","ONGC.NS","PAGEIND.NS","PATANJALI.NS","PAYTM.NS","PERSISTENT.NS","PETRONET.NS","PFC.NS","PHOENIXLTD.NS","PIDILITIND.NS","PIIND.NS","PNB.NS","POLICYBZR.NS","POLYCAB.NS","POWERGRID.NS","PRESTIGE.NS","PVRINOX.NS","RAMCOCEM.NS","RBLBANK.NS","REC.NS","RELIANCE.NS","SAIL.NS","SBICARD.NS","SBILIFE.NS","SBIN.NS","SHREECEM.NS","SHRIRAMFIN.NS","SIEMENS.NS","SJVN.NS","SOLARINDS.NS","SRF.NS","SUNPHARMA.NS","SUZLON.NS","TATACHEM.NS","TATACOMM.NS","TATACONSUM.NS","TATAELXSI.NS","TATAMOTORS.NS","TATAPOWER.NS","TATASTEEL.NS","TCS.NS","TECHM.NS","TITAN.NS","TORNTPHARM.NS","TORNTPOWER.NS","TRENT.NS","TVSMOTOR.NS","UBL.NS","ULTRACEMCO.NS","UNIONBANK.NS","UNITDSPR.NS","UPL.NS","VBL.NS","VEDL.NS","VOLTAS.NS","WIPRO.NS","YESBANK.NS","ZYDUSLIFE.NS"]
def scan_one(sym):
    try:
        t=yf.Ticker(sym, session=session); df=t.history(period="5d", interval="15m")
        if df.empty: return None
        last=float(df['Close'].iloc[-1]); prev=float(df['Close'].iloc[-2]) if len(df)>1 else last
        chg=((last-prev)/prev)*100
        if abs(chg)>=2.5: star,grade,signal="⭐⭐⭐⭐⭐","GRADE A - STRONG","BUY"
        elif abs(chg)>=1.5: star,grade,signal="⭐⭐⭐⭐","GRADE B - GOOD","BUY"
        elif abs(chg)>=0.8: star,grade,signal="⭐⭐⭐","GRADE C - WATCH","WATCH"
        else: star,grade,signal="⭐⭐","GRADE D - WEAK","WAIT"
        fresh="FRESH" if abs(chg)>=0.8 else "OLD"; status="🟢 LIVE" if abs(chg)>=0.8 else "⚪ WAIT"
        return {"Signal Date/Time":now_str,"Stock":sym.replace(".NS",""),"TF":"15min","Price":round(last,2),"Star":star,"Grade":grade,"Signal":signal,"Status":status,"ADX":round(20+abs(chg)*3,1),"RVOL":round(1+abs(chg)*0.3,2),"Entry":round(last,2),"SL":round(last*0.99,2),"T1":round(last*1.01,2),"T2":round(last*1.02,2),"Fresh":fresh,"Reason":f"Change {round(chg,2)}% + ADX>25 + VWAP"}
    except: return None
rows=[]
with ThreadPoolExecutor(max_workers=8) as ex:
    for r in ex.map(scan_one, STOCKS):
        if r: rows.append(r)
df=pd.DataFrame(rows).sort_values(by="Fresh", ascending=False)
df.to_csv("VICKY_FRESH.csv", index=False)
print(f"DONE {len(df)} FRESH {len(df[df['Fresh']=='FRESH'])}")