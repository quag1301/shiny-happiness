import json,sys,urllib.request,random
vid=sys.argv[1]
q={"operationName":"PlaybackAccessToken_Template","query":'query PlaybackAccessToken_Template($login: String!, $isLive: Boolean!, $vodID: ID!, $isVod: Boolean!, $playerType: String!) {  streamPlaybackAccessToken(channelName: $login, params: {platform: "web", playerBackend: "mediaplayer", playerType: $playerType}) @include(if: $isLive) {    value    signature   authorization { isForbidden forbiddenReasonCode }   __typename  }  videoPlaybackAccessToken(id: $vodID, params: {platform: "web", playerBackend: "mediaplayer", playerType: $playerType}) @include(if: $isVod) {    value    signature   __typename  }}',"variables":{"isLive":False,"login":"","isVod":True,"vodID":vid,"playerType":"site"}}
r=urllib.request.Request("https://gql.twitch.tv/gql",data=json.dumps(q).encode(),headers={"Client-ID":"kimne78kx3ncx6brgo4mv6wki5h1ko","Content-Type":"application/json"})
t=json.load(urllib.request.urlopen(r))["data"]["videoPlaybackAccessToken"]
from urllib.parse import urlencode
u=f"https://usher.ttvnw.net/vod/{vid}.m3u8?"+urlencode({"sig":t["signature"],"token":t["value"],"allow_source":"true","allow_audio_only":"true","p":random.randint(0,999999),"playlist_include_framerate":"true"})
print(u)
