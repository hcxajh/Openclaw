#!/bin/bash
# 天气提醒脚本 - 每天早上自动发送郑州天气预报（详细版）

APP_ID="cli_a93b984a24f91cd1"
APP_SECRET="FVgAJ7R4q7ZHMy5N4spswgdYU6FZaCld"
USER_ID="ou_95e8881ead17df0dde6049db1bac3341"

# 获取 access token
TOKEN=$(curl -s -X POST "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal" \
  -H "Content-Type: application/json" \
  -d "{\"app_id\":\"$APP_ID\",\"app_secret\":\"$APP_SECRET\"}" | python3 -c "import sys,json; print(json.load(sys.stdin).get('tenant_access_token',''))")

# 获取详细天气数据
WEATHER=$(curl -s "https://api.open-meteo.com/v1/forecast?latitude=34.7466&longitude=113.6253&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,uv_index_max&timezone=Asia/Shanghai" | python3 -c "
import sys,json
d=json.load(sys.stdin)
ds=d.get('daily',{})
temp_min = ds.get('temperature_2m_min',['N/A'])[1]
temp_max = ds.get('temperature_2m_max',['N/A'])[1]
code = ds.get('weather_code',[0])[1]
uv = ds.get('uv_index_max',[0])[1]
precip = ds.get('precipitation_sum',[0])[1]

# 天气描述
if code == 0:
    weather = '晴'
elif code <= 3:
    weather = '少云'
elif code <= 45:
    weather = '阴'
elif code <= 67:
    weather = '小雨'
else:
    weather = '雨'

# 穿衣建议
if temp_min < 10:
    cloth = '天气较冷，建议穿厚外套'
elif temp_min < 18:
    cloth = '天气凉爽，建议穿薄外套'
else:
    cloth = '天气温暖，适合单衣'

msg = '郑州明日天气预报: ' + weather + ', ' + str(temp_min) + '~' + str(temp_max) + '度, 降水' + str(precip) + 'mm, 紫外线' + str(uv) + ', ' + cloth
print(msg)
")

# 发送飞书消息
curl -s -X POST "https://open.feishu.cn/open-apis/im/v1/messages?receive_id_type=open_id" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"receive_id_type\":\"open_id\",\"receive_id\":\"$USER_ID\",\"msg_type\":\"text\",\"content\":\"{\\\"text\\\":\\\"$WEATHER\\\"}\"}"
