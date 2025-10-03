    amount = 2568
    amount1 = 2568
    todaysprice = 100
    profit = 2

    # NSE API call
    s = session()
    s.headers.update(headers)
    s.get('https://www.nseindia.com/market-data/top-gainers-losers', headers=headers)
    response = s.get("https://www.nseindia.com/api/equity-stockIndices?index=NIFTY%2050").text
    jsond = json.loads(response)
    #print(jsond)
    for row in jsond['data']:
        print(row['symbol']+'---'+str(row['open'])+'---'+str(row['lastPrice'])+'---'+str(row['pChange']))
    
        #print(row['symbol'],row['open'], row['lastPrice'], row['pChange'])


for i in range(36):
    getdata()
    time.sleep(30)
