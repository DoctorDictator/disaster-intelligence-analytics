"""Generate deterministic fictional training records. No network required."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw'
REF = ROOT / 'data/reference'
YEARS = range(2015, 2024)
STATES = dict(zip('AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY'.split(), 'Alabama|Alaska|Arizona|Arkansas|California|Colorado|Connecticut|Delaware|Florida|Georgia|Hawaii|Idaho|Illinois|Indiana|Iowa|Kansas|Kentucky|Louisiana|Maine|Maryland|Massachusetts|Michigan|Minnesota|Mississippi|Missouri|Montana|Nebraska|Nevada|New Hampshire|New Jersey|New Mexico|New York|North Carolina|North Dakota|Ohio|Oklahoma|Oregon|Pennsylvania|Rhode Island|South Carolina|South Dakota|Tennessee|Texas|Utah|Vermont|Virginia|Washington|West Virginia|Wisconsin|Wyoming'.split('|')))
CATS = ['Flood','Hurricane','Tornado','Wildfire','Winter Storm','Thunderstorm']
COUNTRIES = dict(zip('USA CAN MEX BRA ARG CHL COL GBR FRA DEU ESP ITA NOR SWE POL TUR GRC ZAF KEN EGY NGA ETH IND CHN JPN KOR PHL IDN VNM THA BGD PAK NPL AUS NZL'.split(), 'United States|Canada|Mexico|Brazil|Argentina|Chile|Colombia|United Kingdom|France|Germany|Spain|Italy|Norway|Sweden|Poland|Turkey|Greece|South Africa|Kenya|Egypt|Nigeria|Ethiopia|India|China|Japan|South Korea|Philippines|Indonesia|Vietnam|Thailand|Bangladesh|Pakistan|Nepal|Australia|New Zealand'.split('|')))
TICKERS = ['ALL','TRV','PGR','CB','AFL','HIG','SPY']

def damage_string(value, rng):
    if rng.random() < .04: return None
    if rng.random() < .008: return 'UNKNOWN'
    if value == 0: return '0.00K'
    if value >= 1e9: return f'{value/1e9:.3f}B'
    if value >= 1e6: return f'{value/1e6:.3f}M'
    return f'{value/1e3:.2f}K'

def main():
    rng = np.random.default_rng(42)
    RAW.mkdir(parents=True, exist_ok=True); REF.mkdir(parents=True, exist_ok=True)
    state_codes = list(STATES)
    base = rng.integers(500_000, 10_000_000, len(state_codes))
    base[state_codes.index('CA')] = 38_000_000
    base[state_codes.index('TX')] = 27_000_000
    base[state_codes.index('FL')] = 20_000_000
    weights = np.sqrt(base); weights /= weights.sum()
    population = [{'state_code':s,'year':y,'population':int(b*(1.006**(y-2015))*(1+rng.normal(0,.003)))} for s,b in zip(state_codes,base) for y in YEARS]
    pd.DataFrame(population).to_csv(RAW/'state_population.csv',index=False)
    pd.DataFrame({'state_code':state_codes,'state_name':list(STATES.values())}).to_csv(REF/'states.csv',index=False)
    rows=[]; episodes=[]; eid=0
    factors = dict(zip(CATS,[1.4,12,2.4,3,.5,.35]))
    for y in YEARS:
        for ep in range(1050):
            start = pd.Timestamp(f'{y}-01-01') + pd.Timedelta(days=int(rng.integers(0,365)),hours=int(rng.integers(0,24)))
            month=start.month
            p=np.array([.23,.07,.15,.13,.16,.26]); p[1]*= 3 if month in [8,9,10] else .15; p[4]*=3 if month in [12,1,2] else .12; p[3]*=2 if month in [6,7,8,9] else .45; p/=p.sum()
            cat=rng.choice(CATS,p=p); s=rng.choice(state_codes,p=weights)
            if cat=='Hurricane': s=rng.choice(['FL','TX','LA','NC','SC','GA','AL','MS','VA'])
            if cat=='Wildfire': s=rng.choice(['CA','OR','WA','AZ','NM','CO','NV','ID','MT','TX'])
            count=int(rng.integers(1,5)); ep_id=f'{y}-{ep:04d}'; total=0
            for k in range(count):
                eid+=1; begin=start+pd.Timedelta(hours=int(rng.integers(0,36))); duration=float(rng.gamma(2,5)* (3 if cat in ['Hurricane','Flood','Wildfire'] else 1)); end=begin+pd.Timedelta(hours=duration)
                prop=float(rng.lognormal(10.8,2.25)*factors[cat]*(1+duration/50)); crop=float(rng.lognormal(8.5,2)*factors[cat]) if rng.random()<.40 else 0
                if rng.random()<.12: prop=0
                if rng.random()<.003: prop*=150
                total+=prop+crop
                name=STATES[s]; raw_name=name.upper() if rng.random()<.09 else (' '+name+' ' if rng.random()<.07 else name)
                raw_cat=cat.lower()+' ' if rng.random()<.1 else cat
                row=dict(event_id=f'E{eid:07d}',episode_id=ep_id,state=raw_name,event_type=raw_cat,begin_time=begin.strftime('%Y-%m-%d %H:%M:%S'),end_time=end.strftime('%Y-%m-%d %H:%M:%S'),damage_property=damage_string(prop,rng),damage_crops=damage_string(crop,rng),injuries_direct=int(rng.poisson(min(10,prop/4e6))),injuries_indirect=int(rng.poisson(.08)),deaths_direct=int(rng.poisson(min(3,prop/4e7))),deaths_indirect=int(rng.poisson(.02)))
                if rng.random()<.003: row['end_time']='invalid'
                if rng.random()<.003: row['end_time']=(begin-pd.Timedelta(hours=3)).strftime('%Y-%m-%d %H:%M:%S')
                rows.append(row)
            episodes.append((start.normalize(),total))
    storm=pd.DataFrame(rows)
    # Exact duplicates are intentional. Cross-year records belong to the episode year.
    for y in YEARS:
        sub=storm[storm.episode_id.str.startswith(str(y))]; sub=pd.concat([sub,sub.sample(8,random_state=y)],ignore_index=True).sample(frac=1,random_state=y)
        sub.to_csv(RAW/f'storm_events_{y}.csv',index=False)
    global_rows=[]
    for code,name in COUNTRIES.items():
        for y in YEARS:
            for i in range(int(rng.integers(5,25))):
                cat=rng.choice(CATS); loss=float(rng.lognormal(13.5,2.1)*factors[cat]); affected=int(rng.lognormal(7,2))
                global_rows.append(dict(disaster_id=f'G{len(global_rows)+1:06d}',iso3=code,country=name,year=y,category=cat,damage_usd=round(loss,2) if rng.random()>.12 else None,affected_people=affected if rng.random()>.07 else None))
    pd.DataFrame(global_rows).to_csv(RAW/'global_disasters.csv',index=False)
    # Simulated business-day calendar, NOT a real exchange calendar. Remove US federal holidays for a less regular calendar.
    from pandas.tseries.holiday import USFederalHolidayCalendar
    dates=pd.bdate_range('2014-11-01','2024-02-15'); dates=dates.difference(USFederalHolidayCalendar().holidays(dates.min(),dates.max()))
    market=rng.normal(.00035,.010,len(dates)); shock=np.zeros(len(dates))
    for day,total in sorted(episodes,key=lambda x:x[1],reverse=True)[:55]:
        ix=dates.searchsorted(day)
        if ix<len(dates)-2: shock[ix:ix+3]-=min(.027,.007*np.log1p(total/1e7))*np.array([1,.55,.2])
    for i,t in enumerate(TICKERS):
        r=market if t=='SPY' else (.7+i*.055)*market+rng.normal(.00013,.006+i*.00035,len(dates))+shock*(.45+i*.13)
        close=(65+i*13)*np.cumprod(1+r); op=close*(1+rng.normal(0,.004,len(dates))); high=np.maximum(op,close)*(1+rng.uniform(.001,.018,len(dates))); low=np.minimum(op,close)*(1-rng.uniform(.001,.018,len(dates))); vol=(rng.lognormal(14,.35,len(dates))*(1+np.abs(shock)*20)).astype(int)
        pd.DataFrame(dict(date=dates.strftime('%Y-%m-%d'),open=op.round(4),high=high.round(4),low=low.round(4),close=close.round(4),adj_close=close.round(4),volume=vol)).to_csv(RAW/f'prices_{t}.csv',index=False)
    print(f'Wrote {len(storm):,} unique generated events, {len(global_rows):,} international records, and {len(dates):,} sessions per ticker.')
if __name__=='__main__': main()
