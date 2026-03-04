
import pyModeS as pms

data_buffer = []  # [(timestamp, id, amount), ...]

countDF = [0]*25
seen = set()
unique_values = []

countMes  = 0

#
# Quick Search for valid ICAO code 
#

def QuickDecodeEach(dat,idx):
   
    # Mode S packet data (14bytes = 112bits) 
    msg1    = dat[idx+48:idx+62]
    msg_hex = msg1.hex().upper()

    # DF (Downlink Format)
    dfo = (msg1[0]>>3) & 0x001f

    #Check DF 
    if dfo<12:    
        crc     = pms.crc(msg_hex[0:14])
    else:
        crc     = pms.crc(msg_hex)

    #Check CRC
    if crc == 0:
        if (dfo==11)|(dfo==17)|(dfo==18):
            icao = pms.icao(msg_hex)

            if icao not in seen:
                seen.add(icao)
                unique_values.append(icao)
                print(f'{dfo},{crc:06x},{icao}')



def decodeEach(dat,idx,tod,dtMod,chnum,dps,adr3):
   
    ch1Time = int.from_bytes(dat[idx:idx+4])
    ch1prlv = int.from_bytes(dat[idx+4:idx+6])
    ch1dact = int.from_bytes(dat[idx+6:idx+10])
    ch1pr1  = int.from_bytes(dat[idx+10:idx+12])
    ch1pr2  = int.from_bytes(dat[idx+12:idx+14])
    ch1pr3  = int.from_bytes(dat[idx+14:idx+16])
    ch1pr4  = int.from_bytes(dat[idx+16:idx+18])
    ch1cct  = int.from_bytes(dat[idx+18:idx+22])
    ch1ccdt = int.from_bytes(dat[idx+22:idx+26])
    ch1cc1  = int.from_bytes(dat[idx+26:idx+28])
    ch1cc2  = int.from_bytes(dat[idx+28:idx+30])
    ch1cc3  = int.from_bytes(dat[idx+30:idx+32])
    ch1cc4  = int.from_bytes(dat[idx+32:idx+34])
    confdat = int.from_bytes(dat[idx+34:idx+48]) 
    msg1    = dat[idx+48:idx+62]
    msg_hex = msg1.hex().upper()
    message = int.from_bytes(dat[idx+48:idx+62])
    dmtl    = int.from_bytes(dat[idx+62:idx+64])
    dmtlOn  = int.from_bytes(dat[idx+64:idx+66])
    prth    = int.from_bytes(dat[idx+66:idx+68])
    l_th    = int.from_bytes(dat[idx+68:idx+70])
    H_th    = int.from_bytes(dat[idx+70:idx+72])

    df = pms.df(msg_hex)

    if df<12:    
        crc     = pms.crc(msg_hex[0:14])
    else:
        crc     = pms.crc(msg_hex)

    icao = pms.icao(msg_hex)

    #alt= pms.aero.altitude(msg_hex)
    msg_type = pms.typecode(msg_hex)
  
    #print(adr3)
    #print(f'{tod:8d},{dtMod:2x},{ch1Time:08x},{ch1prlv:04x},{message:028x},{df:2d},{ch1prlv:4x},{crc:6x},{icao}')
    if adr3 == 31:
        chnum2 =  chnum + 1
    
    if adr3 == 32:
        chnum2 =  chnum + 9 # 8+1

    #print(f'{df:2d},{crc:6x}')

    if df<25:
        countDF[df] = countDF[df] + 1 

    # if df == 0:
    #      #lat,lon = pms.adsb.position_with_ref(msg_hex,33.58602853333774, 130.44662730732486)
    #print(f'{countMes:8d},{tod:8d},{dtMod:2x},{dps},{chnum2:2d},{ch1Time:08x},{ch1prlv:04x},{message:028x},{df:2d},{ch1prlv:4x},{crc:6x},{icao}')
   

    # if df == 11:
    #      if crc==0:
    #         #print(f'{tod:8d},{dtMod:2x},{chnum2:2d},{ch1Time:08x},{ch1prlv:04x},{message:028x},{df:2d},{ch1prlv:4x},{crc:6x},{icao}')

    #         if icao not in seen:
    #             seen.add(icao)
    #             unique_values.append(icao)

    # if df==18:
    #     #lat,lon = pms.adsb.position_with_ref(msg_hex,33.58602853333774, 130.44662730732486)
    #     print(f'{tod:8d},{dtMod:2x},{ch1Time:08x},{ch1prlv:04x},{message:028x},{df:2d},{ch1prlv:4x},{crc:6x},{icao},{lat},{lon}')

    if crc == 0:    
        # if df==4 or df==5:
        #     print(f'{df},{tod:d},{chnum:1d},{icao}')

        if df==17:
        
            tc = pms.adsb.typecode(msg_hex)
    
            if 4 < tc < 19:
                 #print(msg_hex,crc)
                lat,lon = pms.adsb.position_with_ref(msg_hex,33.58602853333774, 130.44662730732486)
                alt = pms.adsb.altitude(msg_hex)                
                  
                #51310167,26,AB349F,36.06955835374735,140.3606268700133,11600
                print(f'{tod:d},{chnum2:d},{icao},{lat:9.6f},{lon:10.6f},{alt:d},{ch1prlv},{df},{crc:x}')
            
                #print(f'{dps:1d},{tod:8d},{dtMod:2x},{chnum:1d},{ch1Time:08x},{ch1prlv:04x},{icao},{df:2d},{ch1prlv:4x},{icao},{lat:9.6f},{lon:10.6f},{alt:5d}')
                #print(f'{tod:8d},{dtMod:2x},{ch1Time:08x},{ch1prlv:04x},{message:028x},{df:2d},{ch1prlv:4x},{crc:6x},{icao},{lat:9.6f},{lon:10.6f},{alt:5d}')

                #except Exception as e:
                #    print("例外発生:", e)

            else:
                print(f'{tod:d},{chnum2:d},{icao},0,0,0,{ch1prlv},{df},0,{crc:x}')
        
        elif df==18:
            tc = pms.adsb.typecode(msg_hex)

            if 1 < tc < 24:
                 #print(msg_hex,crc)
                lat,lon = pms.adsb.surface_position_with_ref(msg_hex,33.58602853333774, 130.44662730732486)
                alt = 0
                print(f'{tod:d},{chnum2:d},{icao},{lat:9.6f},{lon:10.6f},{alt:d},{ch1prlv},{df},{tc},{crc:x}')
            else:
                print(f'{tod:d},{chnum2:d},{icao},0,0,0,{ch1prlv},{df},{tc},{crc:x}')

    
        else:
               
                if icao== None:
                    icao = 0

                print(f'{tod:d},{chnum2:d},{icao},0,0,0,{ch1prlv},{df},0,{crc:x}')

    else:

        if icao== None:
            icao = 0

        print(f'{tod:d},{chnum2:d},{icao},0,0,0,{ch1prlv},{df},0,{crc:x}')


def hdr_decode(dat):
    size = int.from_bytes(dat[0:2],byteorder='little')
    tick = int.from_bytes(dat[4:12],byteorder='little')
    year = int.from_bytes(dat[12:14],byteorder='little')
    month= int.from_bytes(dat[14:15],byteorder='little')
    day  = int.from_bytes(dat[15:16],byteorder='little')
    hour = int.from_bytes(dat[16:17],byteorder='little')
    mini = int.from_bytes(dat[17:18],byteorder='little')
    sec  = int.from_bytes(dat[18:19],byteorder='little')
    msec = int.from_bytes(dat[19:20],byteorder='little')
    adr0 = int.from_bytes(dat[20:21],byteorder='little')
    adr1 = int.from_bytes(dat[21:22],byteorder='little')
    adr2 = int.from_bytes(dat[22:23],byteorder='little')
    adr3 = int.from_bytes(dat[23:24],byteorder='little')

    port = int.from_bytes(dat[24:26],byteorder='little')
    #print(f'{size},{tick:15d},{year}/{month}/{day} {hour}:{mini}:{sec}.{msec:03d},{adr0}.{adr1}.{adr2}.{adr3},{port}')

    return adr3


# Decode 8ch x 2 signal 
def decode(dat,adr3):

    # Read Header Infrormation
    hdr     = dat[0:2]
    tod     = int.from_bytes(dat[2:5],byteorder='little')
    dtMod   = int.from_bytes(dat[5:6],byteorder='little')
    count   = int.from_bytes(dat[6:8],byteorder='little')
    #Check data existance  
    stat1   = int.from_bytes(dat[8:10],byteorder='little')
    stat2   = int.from_bytes(dat[618:620],byteorder='little')

    #Check 
    #print(f'1,{stat1:04x}')
    #print(f'{tod},{dtMod:02x},{count},{stat1:04x}')
    ##print(f'2,{stat2:04x}')

    data_buffer.append((tod, dtMod, count,stat1))

    for i in range(8):

        if (stat1 >> (i+8))&0x0001==1:

            idx =10+i*76 
            #decodeEach(dat,idx,tod,dtMod,i,1,adr3)
            QuickDecodeEach(dat,idx) 

    if stat2!=0:

        for i in range(8):

            if (stat2 >> (i+8))&0x0001==1:

                idx =  620 + i*76 
                #decodeEach(dat,idx,tod,dtMod,i,2,adr3)
                QuickDecodeEach(dat,idx)





# Readout 1254bytes Fixed-size Data Block 
def read_blocks(filename, block_size = 1228):

    with open(filename, "rb") as f:
        block_num = 0
        while True:

            hdr  = f.read(26)
            data = f.read(block_size)
            adr3 = hdr_decode(hdr)
 
            decode(data,adr3)
 
            if not data:  # EOF
                break
 
            #print(f"Block {block_num}: {len(data)} bytes")
            # 必要なら処理
            # 例: 先頭16バイトを16進表示
            #print(data[:16].hex())
            block_num += 1

            # if block_num >500:
            #     break

    #print(countDF)
    
    #records = [d for d in data_buffer if d[1] == 17]

    #print(records)
    # for record in records:
    #     print(record[0], record[3])

    # for t, _, amount,stat in records:
    #     print(t, amount,stat)
    
    print(seen)
    print(unique_values)
    print(len(seen),len(unique_values))

if __name__ == "__main__":

    #read_blocks("C:\\Users\\tako1\\pywork\\source\\Octpass\\DatFk2025\\R20251218123909487.bin")
 

    read_blocks("d:/Fukuoka202512/data_sysB/20251218/20251218/R20251218123909487.bin")
    #read_blocks("d:/Octpass_20251014_150000.bin")