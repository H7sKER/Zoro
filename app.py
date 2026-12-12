import requests
import json
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from proto import requestmajor_pb2
from proto.mymajorlogin_pb2 import Request
from proto import getlogindatares_pb2
import socket
import struct
import binascii
import time
import re
import asyncio
from gringay import create_protobuf_packet
from h7sker_important import build_login_req, GARENA_COMMON_5001_DEVICE_ID, GARENA_COMMON_6006_P_ICON, GARENA_COMMON_6674_Qq_WZK_ID
with open("Insira_o_nome_do_arquivo.json", "r", encoding="utf-8") as f:
    account = json.load(f)
garena_uid = account["uid"]  # ou use em vez disso = "XXXXX"
garena_password = account["password"]
MUSIC_FILE = "xxxzzzzz.ogg" # any<
token_url = "https://100067.connect.garena.com/oauth/guest/token/grant"
token_headers = {
    "accept-encoding": "gzip",
    "connection": "Keep-Alive",
    "content-type": "application/x-www-form-urlencoded",
    "host": "100067.connect.garena.com",
    "user-agent": "GarenaMSDK/4.0.19P9(SM-S9260 ;Android 9;en;US;)"}
token_data = {
    "uid": garena_uid,
    "password": garena_password, 
    "response_type": "token",
    "client_type": "2",
    "client_id": "100067"}
token_resp = requests.post(token_url, headers=token_headers, data=token_data)
token_json = token_resp.json()
open_id = token_json["open_id"]
access_token = token_json["access_token"]
print("token de acesso obtido com sucesso")
print("open_id:", open_id)
AES_KEY = b'Yg&tc%DEuh6%Zc^8'
AES_IV  = b'6oyZDr22E3ychjM%'
def encrypt(plaintext):
    cipher = AES.new(AES_KEY, AES.MODE_CBC, AES_IV)
    return cipher.encrypt(pad(plaintext, AES.block_size))
proto_bytes = build_login_req(open_id, access_token)
encrypted = encrypt(proto_bytes)
print("solicitação gerada (tamanho:", len(encrypted), "bytes)")
headers1 = {
    "Accept": "*/*",
    "Accept-Encoding": "deflate, gzip",
    "Authorization": "Bearer",
    "Content-Type": "application/x-www-form-urlencoded",
    "Host": "loginbp.ggpolarbear.com",
    "ReleaseVersion": "OB54",
    "User-Agent": "UnityPlayer/2022.3.47f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
    "X-GA": "v1 1",
    "X-Unity-Version": "2022.3.47f1"}
resp1 = requests.post("https://loginbp.ggpolarbear.com/MajorLogin", headers=headers1, data=encrypted, timeout=10)
print("majorLogin status:", resp1.status_code)
jwt_token = None
account_id = None
timestamp = None
enc_key = None
enc_iv = None
if resp1.status_code == 200:
    try:
        pb = Request()
        pb.ParseFromString(resp1.content)
        jwt_token = pb.jwt_token
        account_id = pb.account_id
        timestamp = pb.timestamp
        enc_key = pb.encryption_key.hex()
        enc_iv = pb.encryption_iv.hex()
    except Exception as e:
        print("majorLogin analisar erro:", e)
tcp_ip = None
tcp_port = None
if jwt_token:
    headers2 = {
        "Accept-Encoding": "gzip",
        "Authorization": f"Bearer {jwt_token}",
        "Connection": "Keep-Alive",
        "Content-Type": "application/x-www-form-urlencoded",
        "Expect": "100-continue",
        "Host": "clientbp.ggpolarbear.com",
        "ReleaseVersion": "OB54",
        "User-Agent": "UnityPlayer/2022.3.47f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "X-GA": "v1 1",
        "X-Unity-Version": "2022.3.47f1"}
    resp2 = requests.post("https://clientbp.ggpolarbear.com/GetLoginData", headers=headers2, data=encrypted, timeout=10)
    if resp2.status_code == 200:
        try:
            root = getlogindatares_pb2.Root()
            root.ParseFromString(resp2.content)
            tcp_ip = root.tcpip.split(":")[0]
            tcp_port = int(root.tcpip.split(":")[1])
        except Exception as e:
            print("getlogindata decode erro:", e)
AK = binascii.unhexlify(enc_key) if enc_key else None
AI = binascii.unhexlify(enc_iv) if enc_iv else None
def cry(data, m='e', k=AK, i=AI):
    c = AES.new(k, AES.MODE_CBC, i)
    try:
        if m == 'e':
            return c.encrypt(pad(data, 16))
        else:
            return unpad(c.decrypt(data), 16)
    except:
        return data
def dec_to_hex(n):
    h = hex(n)[2:]
    return "0" + h if len(h) == 1 else h
def encrypt_packet(plain_text, key, iv):
    key = bytes.fromhex(key) if isinstance(key, str) else key
    iv = bytes.fromhex(iv) if isinstance(iv, str) else iv
    plain_text = bytes.fromhex(plain_text)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return cipher.encrypt(pad(plain_text, AES.block_size)).hex()
def GenJoinSquadsPacket(code, AES_KEY, AES_IV):
    fields = {1: 4, 2: {4: "\u0001\u0003\u0007\b\t\n\u000b\f\u0012\r\u000f\u0013\u0018\u0019\u001a #&\"M$')", 5: str(code), 6: 6, 8: 1, 9: {1: "INDIA_NOTINIT?13349462472", 2: 1704, 3: "t^XW\u0015\u0005\tHR\n\u0006\u0000\u0007\u0002V\u0000\u0002]W\u0001W\u0006\u0000\u0002QV\u0007Q\u000fRP\n\u0002\u0000\u0000VQ\u000eW\b\u0017\u0002\u0002MwZDFO\u001c\t\u0018\u0002\u001a\u0012\u0003\u0005H\u0019DdsXTCusYRKcwI\u001fZ\\I\u0007UCAlXhe\u000e\u0010\u0000Nb\r|Cw\u0000e\u0003\u0004\u0004\u0007f_js[`\u0000\u0003jeyYgVE\u0000\u0004\u0017\u0002\u0000M\n^Wg~vp\u001b\u000bX|V\u0004\fE~UR\\\u0004k[_Bb\u0006A\t\u001a\fO\\Ij\u000e{D\u000fv\u000babXWZ\u0000q[F]SNB{Kg\\G\u000f\u0015\u0006Ew\u001cb@}GlvoGL\fc\u0007Uy^P`n@[s\u0004\u0003{g\n\u0017\u000bJMKLZA~HnP\u0005Ac\f\u0007\u001c\u0007aVawc`M\b\u0003\u0000P\f\u0011\u0006\fN\u000fC\r`UCe\u001fUxSrrjTTxqvcxV_[~\u000e\u0012\u0001KWAgC\b`gv\\J_Q@lSy~F\u0003^DgqgR\t\u0010\u0007MW`P~\u001dVCUI\nv]\u0000\u0006weS^\u0001EqiBc`F\u000e\t\u001a\u0006\u0003OdvF\u001fh\u0019lu]_|uYZ\u0002|CWRQv\bwPsY\u000b\u0017\fH\nbk]TS\u0004\u0005_s\\ZIr_Mnt^U\t^cCUcv\t\u0011\u0001HzSC|Xx]u~\u000e\u0004v\u0005\u000bWPzpA|NzCdyFV\u000f\u0014\u0002NtaqEzEz\u0001~ypu@zWK}\u0005e{\u000frIqb\u000e", 4: "w[]V", 6: 13, 7: "\u0016teusVrg\u0017\u0017", 8: "1.130.1", 9: 2, 10: 2, 11: "\u0003bbSQ697o+2UmAdV2KyoVlTlheXp/mocdKXo8C2qE69GjHz1eRHFaVFj3Pplw9CClZfwAngDF/nesTHyWVuUxermxlX1P8+qdPBo1M9iWD1WgvnwYsJRIMoLf3xnJZ246esczH3dq0Xe+MwW4wRtogv5L8or9t9n1V2fc3rCF2Oz6tpmGsiglYmAbMqC6XG2XRmmrQFLBt+ifaaZ9Jyhx/0QGPBtdHBmwvMwoFj6VInw17W3kflU3yttfd4hrpUnaZuzPq3tUH/CxHjxlSNwqeUiCDSVuqVhdbCZd5cFvtNalWcUsJaDUukYAUESYdHvHNaBx+VzwJNPtJyNyw0oeXHjpy6OFScnKAzMOEqYtW53aaALhKrMz0oZjSD6dfMig7YEq23LF8d8DTWJ1WxMb6IRIbbjjnCDjLCn+3uYYyvL4tgnsoxDw5uh8u+lMbRWHXtws+UfpnUeuhd+7ZoKAlyynM+hvKqF2CdPdFeuQK0gFzisplbXAUU+KmMjUIftgLIeGfOVlQ3NY7zTVW0MMlG2g4yEQywfGY1L+enyBng2B7sY4U5SdQcb3IZDhQiwN2WlYK1qKXDZ7PhwJYJfHPhNWNOR861Tyk3a7wIn9HWr0g2ZY+WzbtfyrSnv0vICw2Pemn90zHjRciAIF4x54NLgJ"}, 11: [{1: "IDC4", 2: 3000, 3: "ME"}, {1: "IDC1", 2: 64, 3: "ME"}, {1: "IDC2", 2: 34, 3: "ME"}, {1: "IDC3", 2: 149, 3: "ME"}], 13: "ar", 16: "O", 20: [{1: 3, 2: 374}, {1: 4, 2: 385}, {1: 5, 2: 159}, {1: 29, 2: 200}, {1: 22, 2: 92}, {1: 14, 2: 144}, {1: 21}], 23: "a_5713514385261514763", 24: "https://dl-sg-production.freefiremobile.com/D5A73B5E05EC88BB7181_7104104913_107_1767710870_0", 27: {1: 3, 2: 4}}}
    packet = create_protobuf_packet(fields).hex()
    encrypted = encrypt_packet(packet, AES_KEY, AES_IV)
    header_length_hex = dec_to_hex(len(encrypted) // 2).zfill(8)
    final_packet = "0515" + header_length_hex + encrypted
    return bytes.fromhex(final_packet)
def send_emote(target_uid, emote_id):
    fields = {1: 21, 2: {1: 804266360, 2: 909000001, 5: {1: int(target_uid), 3: int(emote_id)}}}
    packet = create_protobuf_packet(fields).hex()
    enc = encrypt_packet(packet, enc_key, enc_iv)
    l = dec_to_hex(len(enc)//2)
    prefix = "0515000000" if len(l) == 2 else "051500000" if len(l) == 3 else "05150000" if len(l) == 4 else "0515000"
    return bytes.fromhex(prefix + l + enc)
def leave_team():
    fields = {1: 7, 2: {1: int(account_id)}}
    packet = create_protobuf_packet(fields).hex()
    enc = encrypt_packet(packet, enc_key, enc_iv)
    l = dec_to_hex(len(enc)//2)
    prefix = "0515000000" if len(l) == 2 else "051500000" if len(l) == 3 else "05150000" if len(l) == 4 else "0515000"
    return bytes.fromhex(prefix + l + enc)
def decode_varint(data, pos):
    result = shift = 0
    while pos < len(data):
        b = data[pos]
        result |= (b & 0x7F) << shift
        pos += 1
        if not (b & 0x80):
            return result, pos
        shift += 7
    return 0, pos
def encode_varint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            break
    return bytes(out)
def decode_proto(data):
    res = {}
    pos = 0
    while pos < len(data):
        try:
            tag, pos = decode_varint(data, pos)
            if tag == 0: break
            field = tag >> 3
            wire = tag & 7
            key = str(field)
            if wire == 0:
                val, pos = decode_varint(data, pos)
            elif wire == 2:
                length, pos = decode_varint(data, pos)
                chunk = data[pos:pos+length]
                pos += length
                try:
                    s = chunk.decode('utf-8')
                    val = s if all(32 <= ord(c) <= 126 for c in s) else (decode_proto(chunk) or chunk.hex())
                except:
                    val = decode_proto(chunk) or chunk.hex()
            elif wire == 5:
                val = data[pos:pos+4].hex()
                pos += 4
            elif wire == 1:
                val = data[pos:pos+8].hex()
                pos += 8
            else:
                pos += 1
                continue
            if key in res:
                if not isinstance(res[key], list):
                    res[key] = [res[key]]
                res[key].append(val)
            else:
                res[key] = val
        except:
            break
    return res
def extract_region_id(proto):
    if not isinstance(proto, dict):
        return None
    if '17' in proto and isinstance(proto['17'], int):
        return proto['17']
    field5 = proto.get('5')
    if isinstance(field5, dict):
        if '17' in field5 and isinstance(field5['17'], int):
            return field5['17']
        for v in field5.values():
            if isinstance(v, dict) and '17' in v:
                return v['17']
    def search(obj):
        if isinstance(obj, dict):
            for k, v in obj.items():
                if k == '17' and isinstance(v, int) and v > 100000:
                    return v
                found = search(v)
                if found: return found
        elif isinstance(obj, list):
            for item in obj:
                found = search(item)
                if found: return found
        return None
    return search(proto)
def make_length_prefix(data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + data
def build_6674_packet(room: str):
    field1 = (GARENA_COMMON_5001_DEVICE_ID + room).encode()
    inner = bytes.fromhex(GARENA_COMMON_6674_Qq_WZK_ID)
    payload = b"\x0a" + bytes([len(field1)]) + field1 + b"\x12\x8e\x01" + inner
    return make_length_prefix(payload)
def build_6006_auth(room: str, uid: str):
    common = bytes.fromhex(GARENA_COMMON_6006_P_ICON)
    part1 = b"\x0a\x8e\x01" + common
    room_str = (GARENA_COMMON_5001_DEVICE_ID + room).encode()
    part2 = b"\x12" + bytes([len(room_str)]) + room_str
    part3 = bytes.fromhex("2005280130d008380040005001")
    part4 = b"\x5a" + bytes([len(uid)]) + uid.encode()
    part5 = bytes.fromhex("60007000800101")
    payload = part1 + part2 + part3 + part4 + part5
    return make_length_prefix(payload)
def parse_ogg_opus_frames(file_path: str):
    with open(file_path, "rb") as f:
        data = f.read()
    frames = []
    pos = 0
    while pos < len(data) - 27:
        if data[pos:pos+4] != b"OggS":
            pos += 1
            continue
        n_segments = data[pos + 26]
        header_size = 27 + n_segments
        if pos + header_size > len(data):
            break
        seg_table = data[pos+27 : pos+header_size]
        page_size = sum(seg_table)
        page_data = data[pos+header_size : pos+header_size+page_size]
        if page_data[:8] in (b"OpusHead", b"OpusTags"):
            pos += header_size + page_size
            continue
        offset = 0
        for seg_size in seg_table:
            frame = page_data[offset:offset+seg_size]
            if len(frame) > 3:
                frames.append(frame)
            offset += seg_size
        pos += header_size + page_size
    return frames
async def send_music_udp(mcu_ip: str, udp_port: int, f5: int, f3: int, music_file: str = MUSIC_FILE):
    print(f"[Música] carregando {music_file}...")
    try:
        frames = parse_ogg_opus_frames(music_file)
    except Exception as e:
        print(f"[Música] falha ao carregar a música: {e}")
        return
    if not frames:
        print("[Música] nenhum frame Opus encontrado")
        return
    converted = []
    for f in frames:
        if f[0] == 0x78:
            continue
        if f[0] == 0x4b and len(f) > 2 and f[1] == 0x01:
            converted.append(bytes([0x48]) + f[2:])
        else:
            converted.append(f)
    frames = converted
    print(f"[Música] carregado {len(frames)} frames → {mcu_ip}:{udp_port}")
    print(f"[Música] f5 (SSRC) = 0x{f5:08x} | f3 = 0x{f3:04x}")
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    magic = b"\x41\x6f"
    seq = 0x0001
    timestamp = 0x1000
    FRAME_SAMPLES = 960
    FIXED_1 = f5.to_bytes(4, "big")
    FIXED_2 = b"\x00\x00" + f3.to_bytes(2, "big")
    mic_open = b"\x71\xdc\x20\x07\x00\x00\x00\x00\x80\x02\x00\x00\x00\x00" + f3.to_bytes(2, "big")
    try:
        for _ in range(10):
            sock.sendto(mic_open, (mcu_ip, udp_port))
            await asyncio.sleep(0.03)
        print("[Música] microfone ativado e enviado")
        for i, opus_frame in enumerate(frames):
            header = magic + struct.pack(">H", seq & 0xFFFF) + struct.pack(">I", timestamp & 0xFFFFFFFF) + FIXED_1 + FIXED_2
            sock.sendto(header + opus_frame, (mcu_ip, udp_port))
            seq = (seq + 1) & 0xFFFF
            timestamp = (timestamp + FRAME_SAMPLES) & 0xFFFFFFFF
            if i % 250 == 0 and i > 0:
                sock.sendto(mic_open, (mcu_ip, udp_port))
            if i % 50 == 0:
                print(f"[Música] Frame {i}/{len(frames)}")
            await asyncio.sleep(0.020)
        print("[Música] Carregado")
    except Exception as e:
        print(f"[Música] Erro: {e}")
    finally:
        sock.close()
async def do_full_voice(region_id: int, account_id: str, play_music=True):
    room = f"SG_{region_id}"
    print(f"\n[voz] usando room id: {room}")
    SERVERS_6674 = ["148.222.66.211", "148.222.66.222", "148.222.67.12", "148.222.66.243", "148.222.66.14"]
    resp2 = None
    for ip in SERVERS_6674:
        try:
            print(f"[voz] digitando 6674 → {ip}:6674")
            r2, w2 = await asyncio.wait_for(asyncio.open_connection(ip, 6674), timeout=4)
            w2.write(build_6674_packet(room))
            await w2.drain()
            resp2 = await asyncio.wait_for(r2.read(4096), timeout=5)
            w2.close()
            await w2.wait_closed()
            print(f"[voz] 6674 respostas de {ip}")
            break
        except Exception as e:
            print(f"[voz] 6674 falhou {ip}: {e}")
            continue
    if not resp2:
        print("[voz] todos os 6674 servidores falharam")
        return
    mcu_ip = None
    mcu_port = 8006
    ip_match = re.search(rb'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', resp2)
    if ip_match:
        mcu_ip = ip_match.group(1).decode()
        try:
            idx = resp2.find(ip_match.group(0)) + len(ip_match.group(0))
            if idx < len(resp2) and resp2[idx] == 0x10:
                port, _ = decode_varint(resp2, idx + 1)
                mcu_port = port
        except:
            pass
    print(f"[voz] MCU → {mcu_ip}:{mcu_port}")
    if not mcu_ip:
        print("[voz] não MCU ip encontrado")
        return
    print(f"[voz] conectando to MCU {mcu_ip}:{mcu_port}")
    try:
        r3, w3 = await asyncio.open_connection(mcu_ip, mcu_port)
        auth_pkt = build_6006_auth(room, str(account_id))
        w3.write(auth_pkt)
        await w3.drain()
        print("[voz] autenticação enviada")
        resp3 = await asyncio.wait_for(r3.read(4096), timeout=5)
        print(f"[voz] MCU response ({len(resp3)} bytes)")
        body = resp3[4:] if len(resp3) > 4 else resp3
        proto = decode_proto(body)
        udp_port = int(proto.get("2", mcu_port + 2))
        f5 = int(proto.get("13", 0)) & 0xFFFFFFFF
        f3 = int(proto.get("3", 0x13e6))
        print(f"\n[voz] === SUCESSO ===")
        print(f"sala_id     : {room}")
        print(f"mcu_tcp     : {mcu_ip}:{mcu_port}")
        print(f"udp_protocolo_voz   : {mcu_ip}:{udp_port}")
        print(f"f5 (ssrc_voz)   : 0x{f5:08x}")
        print(f"f3          : 0x{f3:04x}")
        print("========================\n")
        async def mcu_keep_alive():
            try:
                counter = 0
                while True:
                    body = bytearray(bytes.fromhex("0a0608091000"))
                    body += encode_varint(f3)
                    pkt = make_length_prefix(bytes(body))
                    w3.write(pkt)
                    await w3.drain()
                    counter += 1
                    if counter % 3 == 0:
                        print(f"[voz] manter conexão #{counter}")
                    try:
                        data = await asyncio.wait_for(r3.read(1024), timeout=0.3)
                        if data:
                            if b"\x08\x0b" in data or (len(data) > 7 and data[6:8] == b"\x08\x0b"):
                                print("[voz] tipo 0x0b → reautenticação")
                                w3.write(build_6006_auth(room, str(account_id)))
                                await w3.drain()
                    except asyncio.TimeoutError:
                        pass
                    await asyncio.sleep(3.5)
            except Exception as e:
                print(f"[voz] Keep-alive encerrado: {e}")
        keep_task = asyncio.create_task(mcu_keep_alive())
        if play_music:
            await send_music_udp(mcu_ip, udp_port, f5, f3, MUSIC_FILE)
        keep_task.cancel()
        try:
            w3.close()
            await w3.wait_closed()
        except:
            pass
    except asyncio.TimeoutError:
        print("[voz] MCU tempor limite de autenticação")
    except Exception as e:
        print(f"[voz] MCU error: {e}")
if tcp_ip and tcp_port and jwt_token and account_id and timestamp and enc_key and enc_iv:
    print("\nIniciando conexão TCP...")
    e_jwt = cry(jwt_token.encode('utf-8'), m='e')
    pkt = bytes.fromhex("840c") + struct.pack(">QII", int(account_id), int(timestamp), len(e_jwt)) + e_jwt
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setblocking(True)
        s.connect((tcp_ip, tcp_port))
        s.sendall(pkt)
        print(f"conectado a {tcp_ip}:{tcp_port}")
        time.sleep(1.0)
        try:
            while True:
                s.settimeout(0.3)
                junk = s.recv(8192)
                if not junk: break
        except:
            pass
        print("\n=== pronto () ===")
        joined = False
        region_id = None
        while True:
            try:
                if not joined:
                    code = input("\nentrando tc to join: ").strip()
                    if code:
                        print(f"entrando: {code}")
                        s.send(GenJoinSquadsPacket(code, enc_key, enc_iv))
                        print("entrada enviada, extraindo region_id...")
                        s.settimeout(0.5)
                        buffer = b""
                        start = time.time()
                        found = False
                        while time.time() - start < 6.0:
                            try:
                                chunk = s.recv(16384)
                                if not chunk: break
                                buffer += chunk
                                pos = 0
                                while pos < len(buffer) - 6:
                                    if buffer[pos] == 0x05:
                                        for len_off in [2, 1, 3]:
                                            try:
                                                length = struct.unpack(">I", b'\x00' + buffer[pos+len_off:pos+len_off+3])[0]
                                                if 10 < length < 5000 and pos + len_off + 3 + length <= len(buffer):
                                                    payload = buffer[pos+len_off+3 : pos+len_off+3+length]
                                                    try:
                                                        decrypted = cry(payload, m='d')
                                                        proto = decode_proto(decrypted)
                                                        rid = extract_region_id(proto)
                                                        if rid:
                                                            region_id = rid
                                                            print(f"\n***** region_id = {region_id} *****")
                                                            found = True
                                                            break
                                                    except: pass
                                            except: pass
                                        if found: break
                                    pos += 1
                                if found: break
                            except socket.timeout:
                                continue
                            except Exception as e:
                                print("recv erro:", e)
                                break
                        if found and region_id:
                            asyncio.run(do_full_voice(region_id, account_id, play_music=True))
                        else:
                            print("não foi possível obter region_id")
                        joined = True
                cmd = input("\ncomando (uid emotea / x=sair / r=região / v=tentar novamente voz): ").strip()
                if cmd.lower() == 'x':
                    s.send(leave_team())
                    joined = False
                    region_id = None
                    print("saiu equipe")
                    continue
                if cmd.lower() == 'r':
                    print(f"region_id = {region_id}")
                    continue
                if cmd.lower() == 'v' and region_id:
                    asyncio.run(do_full_voice(region_id, account_id, play_music=True))
                    continue
                parts = cmd.split()
                if len(parts) >= 2:
                    target, emote_id = parts[0], parts[1]
                    s.send(send_emote(target, emote_id))
                    print(f"emotea {emote_id} → {target}")
            except KeyboardInterrupt:
                print("\nsaindo")
                break
            except Exception as e:
                print("Erro:", e)
else:
    print("falhou")