from proto import requestmajor_pb2
def build_login_req(open_id, access_token):
    msg = requestmajor_pb2.ClientLoginReq()
    msg.login_time = "2026-06-18 00:16:34"
    msg.game_name = "free fire"
    msg.plat_id = 1
    msg.client_version = "1.130.1"
    msg.os_version = "Android OS 9 / API-28 (PQ3B.190801.03250903/G9650ZHU2ARC6)"
    msg.device_type = "Handheld"
    msg.carrier = "Beeline"
    msg.net_type = "WIFI"
    msg.screen_width = 1600
    msg.screen_height = 900
    msg.dpi = "240"
    msg.cpu_info = "x86-64 SSE3 SSE4.1 SSE4.2 AVX | 2865 | 6"
    msg.cpu_freq = 5955
    msg.gpu_name = "Adreno (TM) 640"
    msg.opengl_version = "OpenGL ES 3.1 v1"
    msg.platform_open_id = "Google|900aa806-f3dd-4f96-9370-205f3b4796d0"
    msg.ip_address = ""
    msg.language = "en"
    msg.open_id = open_id
    msg.platform_type = "4"
    msg.device_category = "Handheld"
    msg.device_model = "Honor BVL-AN00"
    msg.country_code = "VN"
    msg.access_token = access_token
    msg.is_new_client = 1
    msg.carrier_2 = "Beeline"
    msg.net_type_2 = "WIFI"
    msg.lib_md5 = "1ac4b80ecf0478a44203bf8fac6120f5"
    msg.perf_metric_1 = 51606
    msg.perf_metric_2 = 48318
    msg.perf_metric_3 = 2519
    msg.perf_metric_4 = 734
    msg.perf_metric_5 = 24396
    msg.perf_metric_6 = 28108
    msg.perf_metric_7 = 50599
    msg.perf_metric_8 = 51606
    msg.channel_type = 3
    msg.lib_path = "/data/app/com.dts.freefiremax-zljhr_ymA1gUvpSu8o5v5g==/lib/arm64"
    msg.architecture_type = 2
    msg.apk_md5_path = "6f165e0dad93a8933dacd1d54724e273|/data/app/com.dts.freefiremax-zljhr_ymA1gUvpSu8o5v5g==/base.apk"
    msg.scan_count = 2
    msg.exception_count = 2
    msg.arch_bits = "64"
    msg.build_number = "2019120827"
    msg.opengl_tier = 3
    msg.opengl_api = "OpenGLES3"
    msg.memory_mb = 255
    msg.device_quality = 4
    msg.city = "Karachi"
    msg.region_code = "VN"
    msg.timezone_offset = 7759
    msg.platform_type_2 = "android_max"
    msg.login_token = "KqsHT9b7tGl/xr8tMZT8sxl7F7jkdgJHuASS1OxtOweesXmQZOo+l0FsoBn45IChG2OCBPvXjpVPRodl4kb1UGfs9R4="
    msg.tpsdk_flags = 111107
    msg.extra_info = '{"cur_rate":null,"support_etc2":true}'
    msg.is_reconnect = 1
    msg.client_architecture = 1
    msg.area_id = "4"
    msg.client_version_code = "4"
    msg.gin_check_data = ""
    return msg.SerializeToString()    
GARENA_COMMON_5001_DEVICE_ID = "FFD58FB4F76F648C2A5E21EBCFA3AAE81B4C9B7D97"
GARENA_COMMON_6674_Qq_WZK_ID = "0811100b18012205486f6e6f722a013930cc80868c023a0961726d36342d76386142004a2432383439663931312d376636662d343834302d386630652d326330656138366639343166522a4646443538464234463736463634384332413545323145424346413341414538314234433942374439375a05766f696365620842564c2d414e30306802720471636f6d180222027367"
GARENA_COMMON_6006_P_ICON = "0807100b18012205486f6e6f722a013930cc80868c023a0961726d36342d76386142004a2432383439663931312d376636662d343834302d386630652d326330656138366639343166522a4646443538464234463736463634384332413545323145424346413341414538314234433942374439375a05766f696365620842564c2d414e30306802720471636f6d"
