api-football logo
Search...
Introduction
Authentication
Architecture
Logos / Images
Sample Scripts
Changelog
Integrations
CDN
Databases Solutions
Widgets
Widgets
Security
Caching Data
Debugging
All available widgets
Before You Begin
Dynamic targeting
Language
Predefined themes
Custom theme
Endpoints
Timezone
Countries
Leagues
Teams
Venues
Standings
Fixtures
Injuries
Predictions
Coachs
Players
Transfers
Trophies
Sidelined
Odds (In-Play)
Odds (Pre-Match)
redocly logoAPI docs by Redocly
Redocly提供的API文档
API-FOOTBALL (3.9.3) 足球API（3.9.3）
support: https://dashboard.api-football.com
支持：https://dashboard.api-football.com
URL: https://www.api-football.com URL: https://www.api-football.com
Introduction 简介
Welcome to Api-Football! You can use our API to access all API endpoints, which can get information about Football Leagues & Cups.
欢迎来到Api-Football！您可以使用我们的API访问所有API端点，以获取有关足球联赛和杯赛的信息。

We have language bindings in C, C#, cURL, Dart, Go, Java, Javascript, NodeJs, Objective-c, OCaml, Php, PowerShell, Python, Ruby, Shell and Swift! You can view code examples in the dark area to the right, and you can switch the programming language of the examples with the tabs in the top right.
我们提供 C、C#、cURL、Dart、Go、Java、Javascript、NodeJs、Objective-c、OCaml、Php、PowerShell、Python、Ruby、Shell 和 Swift 等语言的绑定！您可以在右侧深色区域查看代码示例，还能通过右上角的标签切换示例的编程语言。

The update frequency indicated in the documentation is given as an indication and may vary for certain competitions.
文档中注明的更新频率仅供参考，某些比赛的更新频率可能有所不同。

Authentication 身份验证
We uses API keys to allow access to the API. You can register a new API key in our dashboard.
我们使用API密钥来允许访问API。您可以在我们的控制台中注册新的API密钥。

API-SPORTS : https://v3.football.api-sports.io/
API体育：https://v3.football.api-sports.io/

Our API expects for the API key to be included in all API requests to the server in a header that looks like the following:
我们的API要求在所有发送到服务器的API请求的请求头中包含API密钥，格式如下：

Make sure to replace XxXxXxXxXxXxXxXxXxXxXxXx with your API key.
请确保将XxXxXxXxXxXxXxXxXxXxXxXx替换为您的API密钥。

REQUESTS HEADERS & CORS 请求头与跨域资源共享

The API is configured to work only with GET requests and allows only the headers listed below:
该API仅配置为处理GET请求，且只允许以下列出的标头：

x-apisports-key
If you make non-GET requests or add headers that are not in the list, you will receive an error from the API.
如果您发出非GET请求或添加不在列表中的标头，将会收到API返回的错误。

Some frameworks (especially in JS, nodeJS..) automatically add extra headers, you have to make sure to remove them in order to get a response from the API.
一些框架（尤其是在JS、nodeJS中……）会自动添加额外的标头，你必须确保将其移除，才能从API获得响应。

API-SPORTS Account API-SPORTS账户
If you decided to subscribe directly on our site, you have a dashboard at your disposal at the following url: dashboard
如果您决定直接在我们的网站上订阅，您可以通过以下网址使用控制面板：dashboard

It allows you to: 它允许您：

To follow your consumption in real time
实时跟踪您的消费情况
Manage your subscription and change it if necessary
管理您的订阅，并在必要时进行更改
Check the status of our servers 检查我们服务器的状态
Test all endpoints without writing a line of code.
无需编写任何代码即可测试所有端点。
You can also consult all this information directly through the API by calling the endpoint status.
您也可以通过调用端点status，直接通过API查询所有这些信息。

This call does not count against the daily quota.
此调用不计入每日配额。

get("https://v3.football.api-sports.io/status");

// response
{
    "get": "status",
    "parameters": [],
    "errors": [],
    "results": 1,
    "response": {
        "account": {
            "firstname": "xxxx",
            "lastname": "XXXXXX",
            "email": "xxx@xxx.com"
        },
        "subscription": {
            "plan": "Free",
            "end": "2020-04-10T23:24:27+00:00",
            "active": true
        },
        "requests": {
            "current": 12,
            "limit_day": 100
        }
    }
}
Headers sent as response 作为响应发送的标头
When consuming our API, you will always receive the following headers appended to the response:
使用我们的API时，您总会收到附加在响应中的以下标头：

x-ratelimit-requests-limit: The number of requests allocated per day according to your subscription.
x-ratelimit-requests-limit：根据您的订阅，每天分配的请求数量。
x-ratelimit-requests-remaining: The number of remaining requests per day according to your subscription.
x-ratelimit-requests-remaining：根据您的订阅，每天剩余的请求数量。
X-RateLimit-Limit: Maximum number of API calls per minute.
X-RateLimit-Limit：每分钟的最大API调用次数。
X-RateLimit-Remaining: Number of API calls remaining before reaching the limit per minute.
X-RateLimit-Remaining：达到每分钟限制前剩余的API调用次数。
Rate Limiting Policy 速率限制政策
If you exceed your allowed request rate per minute, either through continuous excessive usage or by generating abnormal traffic spikes, your access may be temporarily or permanently blocked by our firewall without prior notice. This ensures service stability and fair usage for all customers.
如果您每分钟的请求速率超过了允许的范围，无论是由于持续的过度使用还是产生了异常的流量峰值，您的访问可能会被我们的防火墙暂时或永久阻断，且不事先通知。这是为了确保服务的稳定性以及所有客户的公平使用。

Dashboard 仪表盘
dashboard

Requests 请求
requests

Live tester 实时测试器
requests

Architecture 架构
image

Logos / Images 徽标/图片
Calls to logos/images do not count towards your daily quota and are provided for free. However these calls are subject to a rate per second & minute, it is recommended to save this data on your side in order not to slow down or impact the user experience of your application or website. For this you can use CDNs such as bunny.net.
对徽标/图像的调用不计入您的每日配额，且免费提供。不过，这些调用受每秒和每分钟速率限制，建议您在自己这边保存这些数据，以免拖慢或影响您的应用程序或网站的用户体验。为此，您可以使用诸如bunny.net之类的CDN（内容分发网络）。

We have a tutorial available here, which explains how to set up your own media system with BunnyCDN.
我们有一个教程可在此处获取，该教程说明了如何使用BunnyCDN搭建您自己的媒体系统。

Logos, images and trademarks delivered through the API are provided solely for identification and descriptive purposes (e.g., identifying leagues, teams, players or venues). We does not own any of these visual assets, and no intellectual property rights are claimed over them. Some images or data may be subject to intellectual property or trademark rights held by third parties (including but not limited to leagues, federations, or clubs). The use of such content in your applications, websites, or products may require additional authorization or licensing from the respective rights holders. You are fully responsible for ensuring that your usage of any logos, images, or branded content complies with applicable laws in your country or the countries where your services are made available. We are not affiliated with, sponsored by, or endorsed by any sports league, federation, or brand featured in the data provided.
通过API提供的徽标、图像和商标仅用于识别和描述目的（例如，识别联赛、球队、球员或场馆）。我们不拥有这些视觉资产中的任何一项，也不对其主张任何知识产权。某些图像或数据可能受第三方（包括但不限于联赛、联合会或俱乐部）所持有的知识产权或商标权保护。在您的应用程序、网站或产品中使用此类内容可能需要获得相应权利持有人的额外授权或许可。您全权负责确保您对任何徽标、图像或品牌内容的使用符合您所在国家或您的服务所及国家的适用法律。我们与所提供数据中涉及的任何体育联赛、联合会或品牌均无关联、无赞助关系，也未获得其认可。

Sample Scripts 示例脚本
Here are some examples of how the API is used in the main development languages.
以下是API在主要开发语言中的一些使用示例。

You have to replace {endpoint} by the real name of the endpoint you want to call, like leagues or fixtures for example. In all the sample scripts we will use the leagues endpoint as example.
你需要将{endpoint}替换为你想要调用的端点的真实名称，例如leagues或fixtures。在所有示例脚本中，我们将使用leagues端点作为示例。

Also you will have to replace XxXxXxXxXxXxXxXxXxXxXx with your API-KEY provided in the dashboard.
此外，你需要将XxXxXxXxXxXxXxXxXxXxXx替换为你在控制台中获得的API密钥。

C C语言
libcurl

CURL *curl;
CURLcode res;
curl = curl_easy_init();
if(curl) {
  curl_easy_setopt(curl, CURLOPT_CUSTOMREQUEST, "GET");
  curl_easy_setopt(curl, CURLOPT_URL, "https://v3.football.api-sports.io/leagues");
  curl_easy_setopt(curl, CURLOPT_FOLLOWLOCATION, 1L);
  curl_easy_setopt(curl, CURLOPT_DEFAULT_PROTOCOL, "https");
  struct curl_slist *headers = NULL;
  headers = curl_slist_append(headers, "x-apisports-key: XxXxXxXxXxXxXxXxXxXxXxXx");
  curl_easy_setopt(curl, CURLOPT_HTTPHEADER, headers);
  res = curl_easy_perform(curl);
}
curl_easy_cleanup(curl);
C# C#
RestSharp

var client = new RestClient("https://v3.football.api-sports.io/leagues");
client.Timeout = -1;
var request = new RestRequest(Method.GET);
request.AddHeader("x-apisports-key", "XxXxXxXxXxXxXxXxXxXxXxXx");
IRestResponse response = client.Execute(request);
Console.WriteLine(response.Content);
cURL cURL
Curl

curl --request GET \
    --url https://v3.football.api-sports.io/leagues \
    --header 'x-apisports-key: XxXxXxXxXxXxXxXxXxXxXxXx'
Dart 达特
http

var headers = {
  'x-apisports-key': 'XxXxXxXxXxXxXxXxXxXxXxXx',
};
var request = http.Request('GET', Uri.parse('https://v3.football.api-sports.io/leagues'));

request.headers.addAll(headers);

http.StreamedResponse response = await request.send();

if (response.statusCode == 200) {
  print(await response.stream.bytesToString());
}
else {
  print(response.reasonPhrase);
}
Go Go
Native

package main

import (
  "fmt"
  "net/http"
  "io/ioutil"
)

func main() {

  url := "https://v3.football.api-sports.io/leagues"
  method := "GET"

  client := &http.Client {
  }
  req, err := http.NewRequest(method, url, nil)

  if err != nil {
    fmt.Println(err)
    return
  }
  req.Header.Add("x-apisports-key", "XxXxXxXxXxXxXxXxXxXxXxXx")

  res, err := client.Do(req)
  if err != nil {
    fmt.Println(err)
    return
  }
  defer res.Body.Close()

  body, err := ioutil.ReadAll(res.Body)
  if err != nil {
    fmt.Println(err)
    return
  }
  fmt.Println(string(body))
}
Java Java
OkHttp

var myHeaders = new Headers();
myHeaders.append("x-apisports-key", "XxXxXxXxXxXxXxXxXxXxXxXx");

var requestOptions = {
  method: 'GET',
  headers: myHeaders,
  redirect: 'follow'
};
Unirest

Unirest.setTimeouts(0, 0);
HttpResponse<String> response = Unirest.get("https://v3.football.api-sports.io/leagues")
  .header("x-apisports-key", "XxXxXxXxXxXxXxXxXxXxXxXx")
  .asString();
Javascript JavaScript
Fetch

var myHeaders = new Headers();
myHeaders.append("x-apisports-key", "XxXxXxXxXxXxXxXxXxXxXxXx");

var requestOptions = {
  method: 'GET',
  headers: myHeaders,
  redirect: 'follow'
};

fetch("https://v3.football.api-sports.io/leagues", requestOptions)
  .then(response => response.text())
  .then(result => console.log(result))
  .catch(error => console.log('error', error));
jQuery

var settings = {
  "url": "https://v3.football.api-sports.io/leagues",
  "method": "GET",
  "timeout": 0,
  "headers": {
    "x-apisports-key": "XxXxXxXxXxXxXxXxXxXxXxXx",
  },
};

$.ajax(settings).done(function (response) {
  console.log(response);
});
XHR

var xhr = new XMLHttpRequest();
xhr.withCredentials = true;

xhr.addEventListener("readystatechange", function() {
  if(this.readyState === 4) {
    console.log(this.responseText);
  }
});

xhr.open("GET", "https://v3.football.api-sports.io/leagues");
xhr.setRequestHeader("x-apisports-key", "XxXxXxXxXxXxXxXxXxXxXxXx");

xhr.send();
NodeJs 节点.js
Axios

var axios = require('axios');

var config = {
  method: 'get',
  url: 'https://v3.football.api-sports.io/leagues',
  headers: {
    'x-apisports-key': 'XxXxXxXxXxXxXxXxXxXxXxXx',
  }
};

axios(config)
.then(function (response) {
  console.log(JSON.stringify(response.data));
})
.catch(function (error) {
  console.log(error);
});
Native

var https = require('follow-redirects').https;
var fs = require('fs');

var options = {
  'method': 'GET',
  'hostname': 'v3.football.api-sports.io',
  'path': '/leagues',
  'headers': {
    'x-apisports-key': 'XxXxXxXxXxXxXxXxXxXxXxXx',
  },
  'maxRedirects': 20
};

var req = https.request(options, function (res) {
  var chunks = [];

  res.on("data", function (chunk) {
    chunks.push(chunk);
  });

  res.on("end", function (chunk) {
    var body = Buffer.concat(chunks);
    console.log(body.toString());
  });

  res.on("error", function (error) {
    console.error(error);
  });
});

req.end();
Requests

var request = require('request');
var options = {
  'method': 'GET',
  'url': 'https://v3.football.api-sports.io/leagues',
  'headers': {
    'x-apisports-key': 'XxXxXxXxXxXxXxXxXxXxXxXx',
  }
};
request(options, function (error, response) {
  if (error) throw new Error(error);
  console.log(response.body);
});
Unirest

var unirest = require('unirest');
var req = unirest('GET', 'https://v3.football.api-sports.io/leagues')
  .headers({
    'x-apisports-key': 'XxXxXxXxXxXxXxXxXxXxXxXx',
  })
  .end(function (res) {
    if (res.error) throw new Error(res.error);
    console.log(res.raw_body);
  });
Objective-c Objective-c
NSURLSession

#import <Foundation/Foundation.h>

dispatch_semaphore_t sema = dispatch_semaphore_create(0);

NSMutableURLRequest *request = [NSMutableURLRequest requestWithURL:[NSURL URLWithString:@"https://v3.football.api-sports.io/leagues"]
  cachePolicy:NSURLRequestUseProtocolCachePolicy
  timeoutInterval:10.0];
NSDictionary *headers = @{
  @"x-apisports-key": @"XxXxXxXxXxXxXxXxXxXxXxXx",
};

[request setAllHTTPHeaderFields:headers];

[request setHTTPMethod:@"GET"];

NSURLSession *session = [NSURLSession sharedSession];
NSURLSessionDataTask *dataTask = [session dataTaskWithRequest:request
completionHandler:^(NSData *data, NSURLResponse *response, NSError *error) {
  if (error) {
    NSLog(@"%@", error);
    dispatch_semaphore_signal(sema);
  } else {
    NSHTTPURLResponse *httpResponse = (NSHTTPURLResponse *) response;
    NSError *parseError = nil;
    NSDictionary *responseDictionary = [NSJSONSerialization JSONObjectWithData:data options:0 error:&parseError];
    NSLog(@"%@",responseDictionary);
    dispatch_semaphore_signal(sema);
  }
}];
[dataTask resume];
dispatch_semaphore_wait(sema, DISPATCH_TIME_FOREVER);
OCaml 奥卡姆语言
Cohttp

open Lwt
open Cohttp
open Cohttp_lwt_unix

let reqBody =
  let uri = Uri.of_string "https://v3.football.api-sports.io/leagues" in
  let headers = Header.init ()
    |> fun h -> Header.add h "x-apisports-key" "XxXxXxXxXxXxXxXxXxXxXxXx"
  in
  Client.call ~headers `GET uri >>= fun (_resp, body) ->
  body |> Cohttp_lwt.Body.to_string >|= fun body -> body

let () =
  let respBody = Lwt_main.run reqBody in
  print_endline (respBody)
Php PHP
cURL

$curl = curl_init();

curl_setopt_array($curl, array(
  CURLOPT_URL => 'https://v3.football.api-sports.io/leagues',
  CURLOPT_RETURNTRANSFER => true,
  CURLOPT_ENCODING => '',
  CURLOPT_MAXREDIRS => 10,
  CURLOPT_TIMEOUT => 0,
  CURLOPT_FOLLOWLOCATION => true,
  CURLOPT_HTTP_VERSION => CURL_HTTP_VERSION_1_1,
  CURLOPT_CUSTOMREQUEST => 'GET',
  CURLOPT_HTTPHEADER => array(
    'x-apisports-key: XxXxXxXxXxXxXxXxXxXxXxXx',
  ),
));

$response = curl_exec($curl);

curl_close($curl);
echo $response;
Request2

<?php
require_once 'HTTP/Request2.php';
$request = new HTTP_Request2();
$request->setUrl('https://v3.football.api-sports.io/leagues');
$request->setMethod(HTTP_Request2::METHOD_GET);
$request->setConfig(array(
  'follow_redirects' => TRUE
));
$request->setHeader(array(
  'x-apisports-key' => 'XxXxXxXxXxXxXxXxXxXxXxXx',
));
try {
  $response = $request->send();
  if ($response->getStatus() == 200) {
    echo $response->getBody();
  }
  else {
    echo 'Unexpected HTTP status: ' . $response->getStatus() . ' ' .
    $response->getReasonPhrase();
  }
}
catch(HTTP_Request2_Exception $e) {
  echo 'Error: ' . $e->getMessage();
}
Http

$client = new http\Client;
$request = new http\Client\Request;
$request->setRequestUrl('https://v3.football.api-sports.io/leagues');
$request->setRequestMethod('GET');
$request->setHeaders(array(
    'x-apisports-key' => 'XxXxXxXxXxXxXxXxXxXxXxXx'
));
$client->enqueue($request)->send();
$response = $client->getResponse();
echo $response->getBody();
PowerShell PowerShell
RestMethod

$headers = New-Object "System.Collections.Generic.Dictionary[[String],[String]]"
$headers.Add("x-apisports-key", "XxXxXxXxXxXxXxXxXxXxXxXx")

$response = Invoke-RestMethod 'https://v3.football.api-sports.io/leagues' -Method 'GET' -Headers $headers
$response | ConvertTo-Json
Python 蟒蛇语言
http.client

import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/leagues", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Requests

url = "https://v3.football.api-sports.io/leagues"

payload={}
headers = {
  'x-apisports-key': 'XxXxXxXxXxXxXxXxXxXxXxXx',
}

response = requests.request("GET", url, headers=headers, data=payload)

print(response.text)
Ruby 鲁比
Net::HTTP

require 'uri'
require 'net/http'
require 'openssl'

url = URI("https://v3.football.api-sports.io/leagues")

http = Net::HTTP.new(url.host, url.port)
http.use_ssl = true
http.verify_mode = OpenSSL::SSL::VERIFY_NONE

request = Net::HTTP::Get.new(url)
request["x-apisports-key"] = 'XxXxXxXxXxXxXxXxXxXxXxXx'

response = http.request(request)
puts response.read_body
Shell 外壳
Httpie

http --follow --timeout 3600 GET 'https://v3.football.api-sports.io/leagues' \
 x-apisports-key:'XxXxXxXxXxXxXxXxXxXxXxXx' \
wget

wget --no-check-certificate --quiet \
  --method GET \
  --timeout=0 \
  --header 'x-apisports-key: XxXxXxXxXxXxXxXxXxXxXxXx' \
   'https://v3.football.api-sports.io/leagues'
Swift Swift
URLSession

import Foundation
#if canImport(FoundationNetworking)
import FoundationNetworking
#endif

var semaphore = DispatchSemaphore (value: 0)

var request = URLRequest(url: URL(string: "https://v3.football.api-sports.io/leagues")!,timeoutInterval: Double.infinity)
request.addValue("XxXxXxXxXxXxXxXxXxXxXxXx", forHTTPHeaderField: "x-apisports-key")

request.httpMethod = "GET"

let task = URLSession.shared.dataTask(with: request) { data, response, error in
  guard let data = data else {
    print(String(describing: error))
    semaphore.signal()
    return
  }
  print(String(data: data, encoding: .utf8)!)
  semaphore.signal()
}

task.resume()
semaphore.wait()
Changelog 更新日志
3.9.3
Add endpoint players/profiles that returns the list of all available players
添加端点players/profiles，该端点返回所有可用球员的列表

Add endpoint players/teams that returns the list of teams and seasons in which the player played during his career
添加端点players/teams，该端点返回球员职业生涯中所效力的球队及赛季列表。

Endpoint fixtures 端点 fixtures

Add field extra that returns the additional time played in a half
添加字段extra，该字段返回半场的额外比赛时间
Add field standings indicating whether the fixture's competition covers standings (True | False)
添加字段standings，用于指示赛事的竞赛是否包含排名（是|否）
Endpoint fixtures/rounds 端点 fixtures/rounds

Add the dates parameter that allows to retrieve the dates of each round in the response
添加dates参数，该参数允许在响应中获取每一轮的日期
Endpoint fixtures/statistics 端点 fixtures/statistics

Add the half parameter that allows to retrieve the halftime statistics in the response
添加half参数，该参数允许在响应中获取半场统计数据
Endpoint injuries 端点 injuries

Add the ids parameter that allows to retrieve data from several fixtures in one call
添加ids参数，该参数允许在一次调用中从多个赛事中检索数据
Endpoint teams/statistics, more statistics added
端点 teams/statistics，添加了更多统计数据

Goals Over 进球数超
Goals Under 进球数低于
Endpoint sidelined 端点 sidelined

Add the players and coachs parameters that allows to retrieve data from several players/coachs in one call
添加players和coachs参数，这些参数允许在一次调用中检索多个球员/教练的数据。
Endpoint trophies 端点 trophies

Add the players and coachs parameters that allows to retrieve data from several players/coachs in one call
添加players和coachs参数，这些参数允许在一次调用中检索多个球员/教练的数据
3.9.2
Endpoint odds 端点 odds

Add endpoint odds/live 添加端点 odds/live
Add endpoint odds/live/bets 添加端点 odds/live/bets
Endpoint teams 端点 teams

Add parameter code 添加参数 code
Add parameter venue 添加参数 venue
Add endpoint teams/countries 添加端点 teams/countries
Endpoint fixtures 端点 fixtures

Add the ids parameter that allows to retrieve data from several fixtures including events, lineups, statistics and players in one Api call
添加ids参数，该参数允许在一次API调用中从多个固定装置（包括赛事、阵容、统计数据和球员）中检索数据。
Add the Possibility to add several status for the status parameter
增加为status参数添加多个状态的可能性
Add parameter venue 添加参数 venue
Endpoint fixtures/headtohead 端点 fixtures/headtohead

Add the Possibility to add several status for the status parameter
增加为status参数添加多个状态的可能性
Add parameter venue 添加参数 venue
3.8.1
Add endpoint injuries 添加端点 injuries
Add endpoint players/squads 添加端点 players/squads
Add endpoint players/topassists 添加端点 players/topassists
Add endpoint players/topyellowcards 添加端点 players/topyellowcards
Add endpoint players/topredcards 添加端点 players/topredcards
Endpoint fixtures/lineups 端点 fixtures/lineups
Add players positions on the grid 在网格上添加球员位置
Add players' jerseys colors 添加球员的球衣颜色
Endpoint fixtures/events 端点 fixtures/events
add VAR events 添加VAR事件
Endpoint teams 端点 teams
Add tri-code 添加三码
Endpoint teams/statistics, more statistics added
端点 teams/statistics，新增了更多统计数据
Scoring minute 进球分钟
Cards per minute 每分钟牌数
Most played formation 最常用阵型
Penalty statistics 点球统计
Add Coaches Photos 添加教练照片
CDN 内容分发网络
Optimizing Sports Websites with BunnyCDN
使用BunnyCDN优化体育网站
BunnyCDN is a Content Delivery Network (CDN) that delivers a global content distribution experience. With strategically positioned servers, BunnyCDN ensures swift and reliable delivery of static content, optimizing website performance with features like intelligent image optimization, sophisticated caching, and advanced security measures.
BunnyCDN 是一种内容分发网络（CDN），可提供全球化的内容分发体验。凭借战略部署的服务器，BunnyCDN 确保静态内容的快速可靠交付，并通过智能图像优化、复杂缓存和高级安全措施等功能优化网站性能。

Unlocking Media Delivery Excellence with BunnyCDN:
借助BunnyCDN释放卓越的媒体分发能力：

Quick Configuration: Set up your media CDN in just 5 minutes. Define cache times, customize your domain – it's that simple.
快速配置：只需5分钟即可设置您的媒体CDN。定义缓存时间、自定义您的域名——就是这么简单。
Global Accessibility: Leverage BunnyCDN's expansive server network for swift and dependable content delivery worldwide.
全球可访问性：利用BunnyCDN广泛的服务器网络，在全球范围内实现快速且可靠的内容分发。
Customized Configuration: Tailor caching, define cache times, and implement CORS headers to create an efficient and seamless user experience.
自定义配置：定制缓存、定义缓存时间并实施跨域资源共享（CORS）标头，以打造高效且流畅的用户体验。
Own Your Domain: Personalize your media delivery with your domain, enhancing your brand's online presence.
拥有自己的域名：使用您的域名个性化媒体分发，提升品牌的在线影响力。
Robust Security: BunnyCDN integrates advanced security features, guaranteeing a secure environment for delivering your content.
强大的安全性：BunnyCDN 集成了先进的安全功能，为您的内容交付提供安全环境。
Responsive Performance: Experience responsive performance without the need for prior media downloads. Discover the capabilities of BunnyCDN for optimized media delivery.
响应式性能：无需预先下载媒体，即可体验响应式性能。探索BunnyCDN在优化媒体传输方面的能力。
A tutorial is available here on our blog to help you configure it.
我们的博客上有一个教程，这里可以帮助你进行配置。

Databases Solutions 数据库解决方案
Enhance Your Data Management with Aiven
借助Aiven增强您的数据管理能力
Integrating databases into your application can greatly enhance data management and storage. If you're looking for high-performing, flexible, and secure database solutions, we recommend checking out Aiven.
将数据库集成到你的应用程序中可以极大地增强数据管理和存储能力。如果你正在寻找高性能、灵活且安全的数据库解决方案，我们建议你了解一下Aiven。

Aiven is a cloud platform that offers a range of managed database services, including relational databases, NoSQL databases, streaming data processing systems, and much more. Their offerings include PostgreSQL, MySQL, Cassandra, Redis, Kafka, and many other databases, all with simplified management, high availability, and advanced security.
Aiven 是一个云平台，提供一系列托管数据库服务，包括关系型数据库、NoSQL 数据库、流数据处理系统等。其服务包括 PostgreSQL、MySQL、Cassandra、Redis、Kafka 以及许多其他数据库，所有这些都具备简化的管理、高可用性和高级安全性。

Moreover, Aiven provides a free tier to get started, along with testing credits to explore their offerings. This opportunity allows you to evaluate their platform and determine if it meets your needs.
此外，Aiven 提供免费套餐供用户入门，同时还提供测试额度以探索其服务。这个机会能让你评估他们的平台，判断其是否符合你的需求。

One particularly attractive feature of Aiven is that they work with multiple cloud providers, including Google Cloud, Amazon Web Services (AWS), Microsoft Azure, DigitalOcean, and more. This means you have the flexibility to choose the best cloud infrastructure for your project.
Aiven 一个特别吸引人的特点是，它们与多家云服务提供商合作，包括 Google Cloud、Amazon Web Services (AWS)、Microsoft Azure、DigitalOcean 等。这意味着您可以灵活地为您的项目选择最佳的云基础设施。

In terms of reliability, Aiven is committed to providing a 99.99% Service Level Agreement (SLA), ensuring continuous and highly available service.
在可靠性方面，Aiven致力于提供99.99%的服务等级协议（SLA），确保服务的持续和高可用性。

To test their services, visit this page.
要测试他们的服务，请访问此页面。
If you're a developer, explore their DEV center for technical information.
如果你是开发者，可以浏览他们的开发者中心获取技术信息。
Check out Aiven's documentation for detailed information on their services and features.
查看 Aiven 的文档</b0 以获取有关其服务和功能的详细信息。
By integrating Aiven with our API, you can efficiently store, manage, and analyze your data while taking advantage of their cloud database solutions' flexibility and scalability.
通过将Aiven与我们的API集成，您可以高效地存储、管理和分析数据，同时利用其云数据库解决方案的灵活性和可扩展性。

Real-Time Data Management with Firebase
使用Firebase进行实时数据管理
When you're looking for a real-time data management solution for your application, Firebase's Realtime Database is a powerful choice. Explore how Firebase can enhance real-time data management for your application.
当你在为自己的应用寻找实时数据管理解决方案时，Firebase 实时数据库是一个强大的选择。了解 Firebase 如何增强你的应用的实时数据管理能力。

Firebase's Realtime Database offers a cloud-based real-time database that synchronizes data in real-time across users and devices. This makes it an ideal choice for applications that require instant data updates.
Firebase实时数据库提供了一个基于云的实时数据库，能够跨用户和设备实时同步数据。这使其成为需要即时数据更新的应用程序的理想选择。

Why Choose Firebase's Realtime Database?
为什么选择Firebase的实时数据库？

Real-Time Data: Firebase allows you to store real-time data, meaning that updates are instantly propagated to all connected users.
实时数据：Firebase 允许你存储实时数据，这意味着更新会立即推送给所有已连接的用户。
Easy Synchronization: Data is automatically synchronized across all devices, providing a consistent and real-time user experience.
轻松同步：数据会在所有设备间自动同步，提供一致且实时的用户体验。
Built-In Security: Firebase offers flexible security rules to control data access and ensure privacy.
内置安全性：Firebase 提供灵活的安全规则，用于控制数据访问并确保隐私。
Simplified Integration: Firebase's Realtime Database easily integrates with other Firebase services, simplifying backend management.
简化集成：Firebase 的实时数据库可轻松与其他 Firebase 服务集成，简化了后端管理。
Helpful Links: 有用链接：

Explore Firebase's Realtime Database: Discover the features and advantages of Firebase's Realtime Database for efficient real-time data management.
探索Firebase的实时数据库：了解Firebase实时数据库在高效实时数据管理方面的功能和优势。
Firebase's Realtime Database Documentation: Refer to the comprehensive documentation for Firebase's Realtime Database for a smooth integration.
Firebase实时数据库文档：请参考Firebase实时数据库的综合文档，以实现顺利集成。
A tutorial describing each step is available on our blog here.
我们的博客上有一篇描述每个步骤的教程，点击这里即可查看。

Widgets 小部件
API-SPORTS widgets allow you to easily display dynamic sports data on your website.
API-SPORTS 小部件能让您轻松在您的网站上展示 动态体育数据。

They are designed to be: 它们旨在：

Ultra-modular: each component is autonomous
超模块化：每个组件都是自主的
Customisable: language, theme, content, behaviour
可自定义：语言、主题、内容、行为
Easy to integrate: no framework required, a simple HTML tag is all you need
易于集成：无需框架，只需一个简单的HTML标签即可
They use request from your API-SPORTS account and work with all plans, including the free plan.
它们使用来自您API-SPORTS账户的请求，并且适用于所有套餐，包括免费套餐。

Find all the documentation on widgets here
所有关于小部件的文档都可以在这里找到


Security 安全
Our widgets use your account's API-KEY, which must be specified in the data-key attribute of your widget configuration.
我们的小组件使用您账户的API密钥，该密钥必须在小组件配置的data-key属性中指定。

When using these widgets it is important to be aware that your API-KEY will be visible to the users of your site, it is possible to protect yourself from this by allowing only the desired domains or IP in our dashboard. This way no one else can use your API-KEY for you. If you have already set up your widget and have not activated this option, you can reset your API-KEY and activate this option after.
使用这些小部件时，重要的是要注意你的API密钥会对网站用户可见，你可以通过在我们的控制台中只允许特定的域名或IP来保护自己。这样，其他人就无法使用你的API密钥了。如果你已经设置好了小部件但尚未激活此选项，可以重置API密钥，之后再激活该选项。

You can further enhance security by completely hiding your API-KEY from the source code by following this tutorial.
您可以通过遵循本教程，将API密钥从源代码中完全隐藏，从而进一步增强安全性。

Caching Data 缓存数据
By using Widgets, each visit to a page on your website triggers one or more API requests to retrieve data. Without a caching system, your daily quota can be reached very quickly.
使用微件时，每次访问您网站上的页面都会触发一个或多个API请求来检索数据。如果没有缓存系统，您的每日配额可能会很快耗尽。

Example: If a page triggers a single API request per visitor and you receive 80 visits to that page in one minute, this results in 80 API requests. Over a full day, that can add up to 115 200 requests.
示例：如果一个页面每位访客触发一次API请求，且一分钟内该页面有80次访问，那么这会产生80次API请求。一整天下来，这可能累计达到115200次请求。

By implementing a caching system, even with a very short duration, such as 60 seconds, you can drastically reduce the number of requests. The first visit will trigger an API request, but the response will then be cached for the next 60 seconds. This means that if 80 visitors access the same page within that time frame, only the first request will reach the API, while the next 79 will be served directly from the cache.
通过实施缓存系统，即使缓存持续时间很短，例如60秒，也能大幅减少请求数量。首次访问会触发API请求，但响应随后会被缓存60秒。这意味着，如果在这段时间内有80名访问者访问同一页面，只有第一个请求会到达API，而接下来的79个请求将直接从缓存中获取数据。

With this system in place, you reduce usage from 115 200 requests per day to just 1 440.
有了这个系统，你可以将每日请求量从115200次减少到仅1440次。

A full tutorial is available here, explaining step by step how to set up an effective caching system.
完整的教程可在此处获取，其中逐步解释了如何设置有效的缓存系统。

Debugging 调试
If the widget does not display the requested information, it is possible to set the data-show-errors tag to true to display error messages directly in the widget and in the console. This can be due to several things like : (Non-exhaustive list)
如果小部件未显示请求的信息，可以将data-show-errors标签设置为true，以便在小部件和控制台中直接显示错误消息。这可能是由多种原因导致的，例如：（非详尽列表）

You have reached your daily number of requests
您已达到每日请求次数上限
Tags are incorrectly filled in 标签填写不正确
Your API-KEY is incorrect 你的API密钥不正确
All available widgets 所有可用的小部件
Below is a list of all available widgets:
以下是所有可用小部件的列表：

games → list of matches games → 比赛列表
game → details of a match game → 比赛详情
team → team profile team → 团队简介
player → player profile player → 选手资料
standings → league table standings → 联赛积分榜
league → schedule league → 赛程
leagues → list of all leagues leagues → 所有联赛列表
h2h → historical head-to-head h2h → 历史交锋记录
races, race, driver → Formula 1 races、race、driver→一级方程式赛车
fights, fight, fighter → MMA fights、fight、fighter → 综合格斗
Each widget adapts automatically based on the selected sport.
每个小部件会根据所选运动自动调整。

Before You Begin 开始之前
Dynamic targeting 动态目标定位
Some widgets, such as games, can dynamically open other widgets like game, standings, player, and more.
一些小组件，例如games，可以动态打开其他小组件，如game、standings、player等。

This interaction is enabled using the data-target-* attributes.
这种交互是通过 data-target-* 属性实现的。

These attributes allow you to define where the opened widget should be rendered:
这些属性允许你定义打开的小部件应渲染到何处：

modal → renders the widget inside a modal.
modal→在模态框内渲染小组件。
CSS selector (#id or .class) → injects the widget into a specific HTML element on the page.
CSS选择器（#id 或 .class）→ 将小组件嵌入到页面上特定的HTML元素中。
These targeting options are available for:
这些定向选项适用于：

General sports widgets (Football, Basketball, etc.):
通用体育小部件（足球、篮球等）：

data-target-game
data-target-standings
data-target-team
data-target-player
data-target-league
Formula 1 specific: 一级方程式专用：

data-target-race
data-target-ranking
data-target-driver
MMA specific: MMA专用：

data-target-fight
data-target-fighter
Target a container by ID 通过ID定位容器

  <api-sports-widget data-type="games"></api-sports-widget>
  
  <div id="details"></div>

  <api-sports-widget
    data-type="config"
    data-key="Your-Api-Key-Here"
    data-sport="football"
    data-target-game="#details"
  ></api-sports-widget>
Target using modal 使用模态框作为目标

  <api-sports-widget data-type="games"></api-sports-widget>

  <api-sports-widget
    data-type="config"
    data-key="Your-Api-Key-Here"
    data-sport="football"
    data-target-game="modal"
  ></api-sports-widget>
Language 语言
The data-lang attribute allows you to easily switch the interface language of all widgets.
data-lang属性使您能够轻松切换所有小部件的界面语言。

Available languages: 可用语言：
en (English) en（英语）
fr (French) fr（法语）
es (Spanish) es（西班牙语）
it (Italian) it（意大利语）
Example usage 示例用法

<api-sports-widget
  data-type="config"
  data-key="Your-Api-Key"
  data-sport="football"
  data-lang="en"
  data-custom-lang="https://yourdomain.com/lang/en.json"
></api-sports-widget>
Example 示例


Custom translations: 自定义翻译：
For complete control over wording, you can load your own translation file using data-custom-lang.
若要完全掌控措辞，您可以使用data-custom-lang加载自己的翻译文件。

This file must be a valid JSON object following the internal key structure.
此文件必须是遵循内部键结构的有效JSON对象。

You can download the translation file here.
您可以在此处下载翻译文件。

It allows you to: 它允许您：

Override specific labels 覆盖特定标签
Translate missing terms 翻译缺失的术语
Adapt terminology to your audience 根据受众调整术语
Example JSON format: 示例 JSON 格式：

{
  "all": "All",
  "live": "Now Live",
  "finished": "Completed",
  "scheduled": "Coming Up",
  "favorites": "Favorites",
}
You can use data-lang and data-custom-lang
你可以使用data-lang和data-custom-lang
together. 一起
If a key is defined in both, the custom file will take priority.
如果某个键在两者中都有定义，则自定义文件将优先。

Exemple for custom translation 自定义翻译示例

  <api-sports-widget data-type="games" data-target-game="modal"></api-sports-widget>

  <api-sports-widget
    data-type="config"
    data-key="Your-Api-Key-Here"
    data-sport="football"
    data-lang="custom"
    data-custom-lang="https://yourdomain.com/lang/custom.json"
  ></api-sports-widget>
You have a tutorial available here 这里有一个可用的教程 here

Predefined themes 预定义主题
Four built-in themes are available by default. You can set them using the data-theme attribute on any widget.
默认提供四种内置主题。您可以在任何小组件上使用data-theme属性来设置它们。

white (default) white（默认）
grey
dark
blue
Each theme adjusts background colors, text colors, button styles, borders, and more.
每个主题都会调整背景颜色、文本颜色、按钮样式、边框等。

White 白色
 Grey 灰色


Dark 深色
 Blue 蓝色


Custom theme 自定义主题
You can override the default styles by creating your own CSS theme using the data-theme attribute and custom variable declarations.
你可以通过使用data-theme属性和自定义变量声明创建自己的CSS主题，来覆盖默认样式。

Example: 示例：

api-sports-widget[data-theme="MyTheme"] {
  --primary-color: #18cfc0;
  --success-color: #2ecc58;
  --warning-color: #f39c12;
  --danger-color: #e74c3c;
  --light-color: #898989;

  --home-color: var(--primary-color);
  --away-color: #ffc107;

  --text-color: #333;
  --text-color-info: #333;

  --background-color: #fff;

  --primary-font-size: 0.72rem;
  --secondary-font-size: 0.75rem;
  --button-font-size: 0.8rem;
  --title-font-size: 0.9rem;

  --header-text-transform: uppercase;
  --button-text-transform: uppercase;
  --title-text-transform: uppercase;

  --border: 1px solid #95959530;
  --game-height: 2.3rem;
  --league-height: 2.35rem;

  --score-size: 2.25rem;
  --flag-size: 22px;
  --teams-logo-size: 18px;
  --teams-logo-size-xl: 5rem;
  --hover: rgba(200, 200, 200, 0.15);
}
    <api-sports-widget data-type="games"></api-sports-widget>

    <div id="game-container"></div>

    <api-sports-widget
      data-type="config"
      data-key="Your-Api-Key-Here"
      data-sport="football"
      data-theme="MyTheme"
    ></api-sports-widget>
Find all the documentation on widgets here
在此处查找有关微件的所有文档

Timezone 时区
Timezone 时区
Get the list of available timezone to be used in the fixtures endpoint.
获取可用于fixtures端点的可用时区列表。

This endpoint does not require any parameters.
此端点不需要任何参数。

Update Frequency : This endpoint contains all the existing timezone, it is not updated.
更新频率：此端点包含所有现有时区，不会更新。

Recommended Calls : 1 call when you need.
推荐调用次数：需要时调用1次。

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的API密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/timezone

Request samples 请求示例
PhpPythonNode 节点JavaScriptCurl 卷曲Ruby 鲁比

Copy 复制
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/timezone", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "timezone",
"parameters": [ ],
"errors": [ ],
"results": 425,
"paging": {
"current": 1,
"total": 1
},
"response": [
"Africa/Abidjan",
"Africa/Accra",
"Africa/Addis_Ababa",
"Africa/Algiers",
"Africa/Asmara"
]
}
Countries 国家
Countries 国家
Get the list of available countries for the leagues endpoint.
获取leagues端点的可用国家列表。

The name and code fields can be used in other endpoints as filters.
name和code字段可用作其他端点的筛选条件。

To get the flag of a country you have to call the following url: https://media.api-sports.io/flags/{country_code}.svg
要获取一个国家的国旗，你需要调用以下网址：https://media.api-sports.io/flags/{country_code}.svg

Examples available in Request samples "Use Cases".
请求示例中的“用例”部分提供了示例。

All the parameters of this endpoint can be used together.
该端点的所有参数都可以一起使用。

Update Frequency : This endpoint is updated each time a new league from a country not covered by the API is added.
更新频率：每当添加一个API未覆盖的国家的新联赛时，此端点就会更新。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
name 名称	
string 字符串
The name of the country 国家名称

code 代码	
string [ 2 .. 6 ] characters FR, GB-ENG, IT…
字符串 [2..6] 个字符 FR、GB-ENG、IT……
The Alpha code of the country 国家的阿尔法代码

search 搜索	
string = 3 characters 字符串 = 3 个字符
The name of the country 国家名称

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/countries /国家

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/countries", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "countries",
"parameters": {
"name": "england"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Leagues 联赛
Leagues 联赛
Get the list of available leagues and cups.
获取可用联赛和杯赛的列表。

The league id are unique in the API and leagues keep it across all seasons
联盟的id在API中是唯一的，并且联盟在所有seasons中都保持这一ID。

To get the logo of a competition you have to call the following url: https://media.api-sports.io/football/leagues/{league_id}.png
要获取某个赛事的标志，你需要调用以下网址：https://media.api-sports.io/football/leagues/{league_id}.png

This endpoint also returns the coverage of each competition, which makes it possible to know what is available for that league or cup.
此端点还会返回每项赛事的coverage，这样就能了解该联赛或杯赛可提供的内容。

The values returned by the coverage indicate the data available at the moment you call the API, so for a competition that has not yet started, it is normal to have all the features set to False. This will be updated once the competition has started.
覆盖率返回的值表示调用API时当前可用的数据</b0，因此对于尚未开始的比赛，所有功能都设置为False是正常的。比赛开始后，这些值将被更新。

You can find all the leagues ids on our Dashboard.
您可以在我们的仪表板上找到所有联赛的ID。

Example : 示例：

"coverage": {
  "fixtures": {
      "events": true,
      "lineups": true,
      "statistics_fixtures": false,
      "statistics_players": false
  },
  "standings": true,
  "players": true,
  "top_scorers": true,
  "top_assists": true,
  "top_cards": true,
  "injuries": true,
  "predictions": true,
  "odds": false
}
In this example we can deduce that the competition does not have the following features: statistics_fixtures, statistics_players, odds because it is set to False.
在这个例子中，我们可以推断出该赛事不具备以下特征：statistics_fixtures、statistics_players、odds，因为它被设置为False。

The coverage of a competition can vary from season to season and values set to True do not guarantee 100% data availability.
一项赛事的覆盖范围可能因赛季而异，且设置为True的值并不能保证100%的数据可用性。

Some competitions, such as the friendlies, are exceptions to the coverage indicated in the leagues endpoint, and the data available may differ depending on the match, including livescore, events, lineups, statistics and players.
有些比赛，例如friendlies，是leagues端点中所示覆盖范围的例外情况，可用数据可能因比赛而异，包括实时比分、赛事、阵容、统计数据和球员。

Competitions are automatically renewed by the API when a new season is available. There may be a delay between the announcement of the official calendar and the availability of data in the API.
当新赛季开始时，竞赛会通过API自动更新。官方赛程公布与API中数据可用之间可能存在延迟。

For Cup competitions, fixtures are automatically added when the two participating teams are known. For example if the current phase is the 8th final, the quarter final will be added once the teams playing this phase are known.
对于Cup赛事，当确定两支参赛队伍后，赛程会自动添加。例如，如果当前阶段是八分之一决赛，那么一旦确定该阶段的参赛队伍，四分之一决赛就会被添加进去。

Examples available in Request samples "Use Cases".
请求示例中的“用例”部分提供了示例。

Most of the parameters of this endpoint can be used together.
此端点的大多数参数可以一起使用。

Update Frequency : This endpoint is updated several times a day.
更新频率：此端点每天更新数次。

Recommended Calls : 1 call per hour.
推荐通话次数：每小时1次。

query Parameters 查询参数
id 标识	
integer 整数
The id of the league 联赛的标识

name 名称	
string 字符串
The name of the league 联赛名称

country 国家	
string 字符串
The country name of the league 联赛所属国家的名称

code 代码	
string [ 2 .. 6 ] characters FR, GB-ENG, IT…
字符串 [2..6] 个字符 FR、GB-ENG、IT…
The Alpha code of the country 国家的阿尔法代码

season 赛季	
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

team 球队	
integer 整数
The id of the team 球队的标识

type 类型	
string 字符串
Enum: "league" "cup" 枚举："联赛" "杯赛
The type of the league 联赛类型

current 当前	
string 字符串 Return the list of active seasons or the las...
返回活跃赛季列表或最新的……
Show pattern 显示模式
Enum: "true" "false" 枚举："true" "false
The state of the league 联赛状态

search 搜索	
string >= 3 characters 字符串 >= 3 个字符
The name or the country of the league
联赛的名称或所属国家

last 最后	
integer <= 2 characters 整数 <= 2 个字符
The X last leagues/cups added in the API
API中最近添加的X个联赛/杯赛

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/leagues /联赛

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/leagues", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "leagues",
"parameters": {
"id": "39"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Seasons 赛季
Get the list of available seasons. 获取可用赛季的列表。

All seasons are only 4-digit keys, so for a league whose season is 2018-2019 like the English Premier League (EPL), the 2018-2019 season in the API will be 2018.
所有赛季都只是4位数字的密钥，因此对于像英格兰足球超级联赛（EPL）这样赛季为2018-2019的联赛，API中的2018-2019赛季将是2018。

All seasons can be used in other endpoints as filters.
所有seasons都可以在其他端点中用作筛选条件。

This endpoint does not require any parameters.
此端点不需要任何参数。

Update Frequency : This endpoint is updated each time a new league is added.
更新频率：每次添加新联赛时，此端点都会更新。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/leagues/seasons

Request samples 请求示例
PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/leagues/seasons", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "leagues/seasons",
"parameters": [ ],
"errors": [ ],
"results": 12,
"paging": {
"current": 1,
"total": 1
},
"response": [
2008,
2010,
2011,
2012,
2013,
2014,
2015,
2016,
2017,
2018,
2019,
2020
]
}
Teams 球队
Teams information 球队信息
Get the list of available teams. 获取可用球队列表。

The team id are unique in the API and teams keep it among all the leagues/cups in which they participate.
团队的id在API中是唯一的，并且球队在其参与的所有联赛/杯赛中都保持这一标识。

To get the logo of a team you have to call the following url: https://media.api-sports.io/football/teams/{team_id}.png
要获取球队的logo，你需要调用以下网址：https://media.api-sports.io/football/teams/{team_id}.png

You can find all the teams ids on our Dashboard.
您可以在我们的仪表板上找到所有球队的ID。

Examples available in Request samples "Use Cases".
请求示例中的“用例”部分提供了示例。

All the parameters of this endpoint can be used together.
该端点的所有参数都可以一起使用。

This endpoint requires at least one parameter.
此端点至少需要一个参数。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

Tutorials : 教程：

HOW TO GET ALL TEAMS AND PLAYERS FROM A LEAGUE ID
如何从联赛ID获取所有球队和球员
query Parameters 查询参数
id 标识	
integer 整数
The id of the team 球队的标识

name 名称	
string 字符串
The name of the team 球队的名称

league 联赛	
integer 整数
The id of the league 联赛的标识

season 赛季	
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

country 国家	
string 字符串
The country name of the team 球队所属国家的名称

code 代码	
string = 3 characters 字符串 = 3 个字符
The code of the team 球队代码

venue 场馆	
integer 整数
The id of the venue 场馆的标识

search 搜索	
string >= 3 characters 字符串 >= 3 个字符
The name or the country name of the team
球队的名称或国家名称

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/teams /球队

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/teams?id=33", headers=headers)

res = conn.getresponse()
data = res.read()
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "teams",
"parameters": {
"id": "33"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Teams statistics 球队统计数据
Returns the statistics of a team in relation to a given competition and season.
返回某支球队在特定赛事和赛季中的统计数据。

It is possible to add the date parameter to calculate statistics from the beginning of the season to the given date. By default the API returns the statistics of all games played by the team for the competition and the season.
可以添加date参数来计算从赛季开始到指定日期的统计数据。默认情况下，该API会返回球队在该赛事及赛季中所有已进行比赛的统计数据。

Update Frequency : This endpoint is updated twice a day.
更新频率：此端点每天更新两次。

Recommended Calls : 1 call per day for the teams who have at least one fixture during the day otherwise 1 call per week.
推荐通话次数：当天有至少一场比赛的球队，每天1次通话；否则，每周1次通话。

Here is an example of what can be achieved
以下是可以实现的示例

demo-teams-statistics

query Parameters 查询参数
league 联赛
required 必填
integer 整数
The id of the league 联赛的标识

season 赛季
required 必填
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

team 球队
required 必填
integer 整数
The id of the team 球队的标识

date 日期	
stringYYYY-MM-DD 字符串YYYY-MM-DD
The limit date 截止日期

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/teams/statistics

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/teams/statistics?season=2019&team=33&league=39", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "teams/statistics",
"parameters": {
"league": "39",
"season": "2019",
"team": "33"
},
"errors": [ ],
"results": 11,
"paging": {
"current": 1,
"total": 1
},
"response": {
"league": {},
"team": {},
"form": "WDLDWLDLDWLWDDWWDLWWLWLLDWWDWDWWWWDWDW",
"fixtures": {},
"goals": {},
"biggest": {},
"clean_sheet": {},
"failed_to_score": {},
"penalty": {},
"lineups": [],
"cards": {}
}
}
Teams seasons 球队赛季
Get the list of seasons available for a team.
获取一支球队可用的赛季列表。

Examples available in Request samples "Use Cases".
请求示例中的“用例”部分提供了示例。

This endpoint requires at least one parameter.
此端点至少需要一个参数。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
team 球队
required 必填
integer 整数
The id of the team 球队的标识

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/teams/seasons /teams/赛季

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/teams/seasons?team=33", headers=headers)

res = conn.getresponse()
data = res.read()
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "teams/seasons",
"parameters": {
"team": "33"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
2010,
2011,
2012,
2013,
2014,
2015,
2016,
2017,
2018,
2019,
2020,
2021
]
}
Teams countries 球队国家
Get the list of countries available for the teams endpoint.
获取可用于teams端点的国家列表。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/teams/countries /teams/国家

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/teams/countries", headers=headers)

res = conn.getresponse()
data = res.read()
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "teams/countries",
"parameters": [ ],
"errors": [ ],
"results": 258,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Venues 场馆
Venues 场馆
Get the list of available venues. 获取可用场地列表。

The venue id are unique in the API.
场馆的id在API中是唯一的。

To get the image of a venue you have to call the following url: https://media.api-sports.io/football/venues/{venue_id}.png
要获取场馆的图片，你必须调用以下网址：https://media.api-sports.io/football/venues/{venue_id}.png

Examples available in Request samples "Use Cases".
请求示例中的“用例”部分提供了示例。

All the parameters of this endpoint can be used together.
该端点的所有参数都可以一起使用。

This endpoint requires at least one parameter.
此端点至少需要一个参数。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
id 标识	
integer 整数
The id of the venue 场馆的标识

name 名称	
string 字符串
The name of the venue 场馆名称

city 城市	
string 字符串
The city of the venue 场馆所在城市

country 国家	
string 字符串
The country name of the venue 场馆所在国家的名称

search 搜索	
string >= 3 characters 字符串 >= 3 个字符
The name, city or the country of the venue
场馆的名称、所在城市或国家

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/venues /场馆

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/venues?id=556", headers=headers)

res = conn.getresponse()
data = res.read()
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "venues",
"parameters": {
"id": "556"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Standings 排名
Standings 排名
Get the standings for a league or a team.
获取一个联赛或一支球队的排名。

Return a table of one or more rankings according to the league / cup.
根据联赛/杯赛返回一个或多个排名表。

Some competitions have several rankings in a year, group phase, opening ranking, closing ranking etc…
有些比赛一年有多个排名，包括小组赛阶段排名、开赛前排名、收官排名等……

Examples available in Request samples "Use Cases".
请求示例中的“用例”部分提供了示例。

Most of the parameters of this endpoint can be used together.
此端点的大多数参数可以一起使用。

Update Frequency : This endpoint is updated every hour.
更新频率：此端点每小时更新一次。

Recommended Calls : 1 call per hour for the leagues or teams who have at least one fixture in progress otherwise 1 call per day.
推荐调用次数：对于至少有一场比赛正在进行的联赛或球队，每小时调用1次，否则每天调用1次。

Tutorials : 教程：

HOW TO GET STANDINGS FOR ALL CURRENT SEASONS
如何获取所有当前赛季的排名
query Parameters 查询参数
league 联赛	
integer 整数
The id of the league 联赛的标识

season 赛季
required 必填
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

team 球队	
integer 整数
The id of the team 球队的标识

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/standings /排名

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/standings?league=39&season=2019", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "standings",
"parameters": {
"league": "39",
"season": "2019"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Fixtures 赛事
Rounds 回合
Get the rounds for a league or a cup.
获取联赛或杯赛的轮次。

The round can be used in endpoint fixtures as filters
round可用作端点赛事中的筛选条件

Examples available in Request samples "Use Cases".
请求示例中的“用例”部分提供了示例。

Update Frequency : This endpoint is updated every day.
更新频率：此端点每天更新。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
league 联赛
required 必填
integer 整数
The id of the league 联赛的标识

season 赛季
required 必填
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

current 当前	
boolean 布尔值
Enum: "true" "false" 枚举："true" "false
The current round only 仅当前轮次

dates 日期	
boolean 布尔值
Default: false 默认值：false
Enum: "true" "false" 枚举："true" "false
Add the dates of each round in the response
在回复中添加每一轮的日期

timezone 时区	
string 字符串
A valid timezone from the endpoint Timezone
来自端点Timezone的有效时区

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/fixtures/rounds /fixtures/轮次

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/fixtures/rounds?season=2019&league=61", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json
Example 示例

Default
Default 默认

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "fixtures/rounds",
"parameters": {
"league": "39",
"season": "2019"
},
"errors": [ ],
"results": 38,
"paging": {
"current": 1,
"total": 1
},
"response": [
"Regular Season - 1",
"Regular Season - 2",
"Regular Season - 3",
"Regular Season - 4",
"Regular Season - 5",
"Regular Season - 6",
"Regular Season - 7",
"Regular Season - 8",
"Regular Season - 9",
"Regular Season - 10",
"Regular Season - 11",
"Regular Season - 12",
"Regular Season - 13",
"Regular Season - 14",
"Regular Season - 15",
"Regular Season - 16",
"Regular Season - 17",
"Regular Season - 18",
"Regular Season - 18",
"Regular Season - 19",
"Regular Season - 20",
"Regular Season - 21",
"Regular Season - 22",
"Regular Season - 23",
"Regular Season - 24",
"Regular Season - 25",
"Regular Season - 26",
"Regular Season - 27",
"Regular Season - 28",
"Regular Season - 29",
"Regular Season - 30",
"Regular Season - 31",
"Regular Season - 32",
"Regular Season - 33",
"Regular Season - 34",
"Regular Season - 35",
"Regular Season - 36",
"Regular Season - 37",
"Regular Season - 38"
]
}
Fixtures 赛程 For all requests to fixtures you can add the query parameter timezone to your request in order to retrieve the list of matches in the time zone of your choice like “Europe/London“ /fixtures
For all requests to fixtures you can add the query parameter timezone to your request in order to retrieve the list of matches in the time zone of your choice like “Europe/London“
对于所有获取赛事安排的请求，您可以在请求中添加查询参数timezone，以便获取您所选时区的赛事列表，例如“Europe/London”。

To know the list of available time zones you have to use the endpoint timezone.
要了解可用时区列表，您必须使用timezone端点。

Available fixtures status 可用的赛事状态

SHORT 简短	LONG 长	TYPE 类型	DESCRIPTION 描述
TBD 待定	Time To Be Defined 待确定时间	Scheduled 已安排	Scheduled but date and time are not known
已安排但日期和时间未知
NS	Not Started 未开始	Scheduled 已安排	
1H 上半年	First Half, Kick Off 上半场，开球	In Play 进行中	First half in play 上半场进行中
HT	Halftime 半场	In Play 进行中	Finished in the regular time 在常规时间结束
2H 下半场	Second Half, 2nd Half Started 下半场，下半场已开始	In Play 进行中	Second half in play 下半场进行中
ET 加时赛	Extra Time 加时赛	In Play 进行中	Extra time in play 比赛中的加时赛
BT 休息时间	Break Time 休息时间	In Play 进行中	Break during extra time 加时赛中的休息时间
P 点球	Penalty In Progress 点球进行中	In Play 进行中	Penaly played after extra time 加时赛后进行的点球
SUSP	Match Suspended 比赛暂停	In Play 进行中	Suspended by referee's decision, may be rescheduled another day
因裁判决定暂停，可能会改期至另一天进行
INT	Match Interrupted 比赛中断	In Play 进行中	Interrupted by referee's decision, should resume in a few minutes
因裁判的判罚中断，几分钟后将恢复比赛
FT 全场结束	Match Finished 比赛结束	Finished 已结束	Finished in the regular time 在常规时间内结束
AET 加时赛	Match Finished 比赛结束	Finished 完成	Finished after extra time without going to the penalty shootout
加时赛后结束，未进入点球大战
PEN 点球	Match Finished 比赛结束	Finished 完成	Finished after the penalty shootout 点球大战后结束
PST 太平洋标准时间	Match Postponed 比赛延期	Postponed 推迟	Postponed to another day, once the new date and time is known the status will change to Not Started
推迟至另一天，一旦确定新的日期和时间，状态将变为未开始
CANC 取消	Match Cancelled 比赛取消	Cancelled 取消	Cancelled, match will not be played
已取消，比赛将不会进行
ABD 美国	Match Abandoned 比赛中止	Abandoned 已放弃	Abandoned for various reasons (Bad Weather, Safety, Floodlights, Playing Staff Or Referees), Can be rescheduled or not, it depends on the competition
因各种原因（恶劣天气、安全问题、泛光灯故障、参赛人员或裁判问题）而中止，可能会重新安排，也可能不会，这取决于比赛情况。
AWD	Technical Loss 技术性失利	Not Played 未进行	
WO	WalkOver 弃权	Not Played 未进行	Victory by forfeit or absence of competitor
因对手弃权或缺席而获胜
LIVE 直播	In Progress 进行中	In Play 进行中	Used in very rare cases. It indicates a fixture in progress but the data indicating the half-time or elapsed time are not available
用于极少数情况。它表示一场正在进行的比赛，但无法获取半场时间或已用时间的数据。
Fixtures with the status TBD may indicate an incorrect fixture date or time because the fixture date or time is not yet known or final. Fixtures with this status are checked and updated daily. The same applies to fixtures with the status PST, CANC.
状态为TBD的赛事可能意味着赛事日期或时间不正确，因为该日期或时间尚未确定或最终敲定。此状态的赛事会每日进行检查和更新。状态为PST、CANC的赛事也是如此。

The fixtures ids are unique and specific to each fixture. In no case an ID will change.
赛事的ID是唯一的，且特定于每场赛事。在任何情况下，ID都不会改变。

Not all competitions have livescore available and only have final result. In this case, the status remains in NS and will be updated in the minutes/hours following the match (this can take up to 48 hours, depending on the competition).
并非所有比赛都有实时比分，只有final result。在这种情况下，状态将保持为NS，并会在比赛结束后的几分钟/几小时内更新（根据比赛的不同，这可能需要长达48小时）。

Although the data is updated every 15 seconds, depending on the competition there may be a delay between reality and the availability of data in the API.
尽管数据每15秒更新一次，但根据比赛情况，实际情况与API中数据的可用性之间可能存在延迟。

Update Frequency : This endpoint is updated every 15 seconds.
更新频率：此端点每15秒更新一次。

Recommended Calls : 1 call per minute for the leagues, teams, fixtures who have at least one fixture in progress otherwise 1 call per day.
推荐调用次数：对于有至少一场比赛正在进行的联赛、球队和赛事，每分钟调用1次；否则，每天调用1次。

Here are several examples of what can be achieved
以下是一些可以实现的示例

demo-fixtures

query Parameters 查询参数
id 标识	
integer 整数
Value: "id" 值："id
The id of the fixture 赛事的ID

ids 标识	
stringMaximum of 20 fixtures ids 字符串最多20个赛事ID
Value: "id-id-id" 值："id-id-id
One or more fixture ids 一个或多个赛事 ID

live 直播	
string 字符串
Enum: "all" "id-id" 枚举："全部" "id-id
All or several leagues ids 所有或多个联赛ID

date 日期	
stringYYYY-MM-DD 字符串YYYY-MM-DD
A valid date 有效的日期

league 联赛	
integer 整数
The id of the league 联赛的标识

season 赛季	
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

team 球队	
integer 整数
The id of the team 球队的标识

last 最后	
integer <= 2 characters 整数 <= 2 个字符
For the X last fixtures 最近X场比赛

next 下一个	
integer <= 2 characters 整数 <= 2 个字符
For the X next fixtures 用于接下来的X场比赛

from 从	
stringYYYY-MM-DD 字符串YYYY-MM-DD
A valid date 有效的日期

to 到	
stringYYYY-MM-DD 字符串YYYY-MM-DD
A valid date 有效的日期

round 取整	
string 字符串
The round of the fixture 赛事的轮次

status 状态	
string 字符串
Enum: "NS" "NS-PST-FT" 枚举："NS" "NS-PST-FT
One or more fixture status short 一个或多个赛事状态简称

venue 场馆	
integer 整数
The venue id of the fixture 比赛的场馆ID

timezone 时区	
string 字符串
A valid timezone from the endpoint Timezone
来自端点Timezone的有效时区

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/fixtures

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/fixtures?live=all", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "fixtures",
"parameters": {
"live": "all"
},
"errors": [ ],
"results": 4,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Head To Head 正面交锋
Get heads to heads between two teams.
获取两支球队之间的交锋记录。

Update Frequency : This endpoint is updated every 15 seconds.
更新频率：此端点每15秒更新一次。

Recommended Calls : 1 call per minute for the leagues, teams, fixtures who have at least one fixture in progress otherwise 1 call per day.
推荐调用次数：对于有至少一场比赛正在进行的联赛、球队和赛事，每分钟调用1次；否则，每天调用1次。

Here is an example of what can be achieved
以下是可以实现的示例

demo-h2h

query Parameters 查询参数
h2h 面对面交锋
required 必填
stringID-ID
The ids of the teams 球队的标识

date 日期	
stringYYYY-MM-DD 字符串YYYY-MM-DD
league 联赛	
integer 整数
The id of the league 联赛的标识

season 赛季	
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

last 最后	
integer 整数
For the X last fixtures 最近X场比赛

next 下一个	
integer 整数
For the X next fixtures 对于接下来的X场比赛

from 从	
stringYYYY-MM-DD 字符串YYYY-MM-DD
to 至	
stringYYYY-MM-DD 字符串YYYY-MM-DD
status 状态	
string 字符串
Enum: "NS" "NS-PST-FT" 枚举："NS" "NS-PST-FT
One or more fixture status short 一个或多个赛事状态短缺

venue 场馆	
integer 整数
The venue id of the fixture 比赛的场地ID

timezone 时区	
string 字符串
A valid timezone from the endpoint Timezone
来自端点Timezone的有效时区

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/fixtures/headtohead

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/fixtures/headtohead?h2h=33-34", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "fixtures/headtohead",
"parameters": {
"h2h": "33-34",
"last": "1"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Statistics 统计数据
Get the statistics for one fixture.
获取一场比赛的统计数据。

Available statistics 可用统计数据

Shots on Goal 射正球门次数
Shots off Goal 射偏球门
Shots insidebox 禁区内射门
Shots outsidebox 禁区外射门
Total Shots 总射门次数
Blocked Shots 被封堵的射门
Fouls 犯规
Corner Kicks 角球
Offsides 越位
Ball Possession 控球率
Yellow Cards 黄牌
Red Cards 红牌
Goalkeeper Saves 守门员扑救
Total passes 总传球次数
Passes accurate 精准传球
Passes % 传球成功率
Update Frequency : This endpoint is updated every minute.
更新频率：此端点每分钟更新一次。

Recommended Calls : 1 call every minute for the teams or fixtures who have at least one fixture in progress otherwise 1 call per day.
推荐调用：对于有至少一场比赛正在进行的球队或赛事，每分钟调用1次；否则，每天调用1次。

Here is an example of what can be achieved
以下是可以实现的示例

demo-statistics

query Parameters 查询参数
fixture 赛事
required 必填
integer 整数
The id of the fixture 赛事的ID

team 球队	
integer 整数
The id of the team 球队的标识

type 类型	
string 字符串
The type of statistics 统计类型

half 一半	
boolean 布尔值
Default: false 默认值：false
Enum: "true" "false" 枚举："true" "false
Add the halftime statistics in the response Data start from 2024 season for half parameter
在响应中添加半场统计数据 Data start from 2024 season for half parameter

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/fixtures/statistics

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/fixtures/statistics?fixture=215662&team=463", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json
Example 示例

Default
Default 默认

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "fixtures/statistics",
"parameters": {
"team": "463",
"fixture": "215662"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Events 事件
Get the events from a fixture. 从一场比赛中获取赛事信息。

Available events 可用事件

TYPE 类型				
Goal 进球	Normal Goal 普通进球	Own Goal 乌龙球	Penalty 点球	Missed Penalty 罚失点球
Card 牌	Yellow Card 黄牌	Red card 红牌		
Subst 物质	Substitution [1, 2, 3...] 换人 [1, 2, 3...]			
Var 视频助理裁判	Goal cancelled 进球取消	Penalty confirmed 点球确认		
VAR events are available from the 2020-2021 season.
VAR事件从2020-2021赛季开始可用。
Update Frequency : This endpoint is updated every 15 seconds.
更新频率：此端点每15秒更新一次。

Recommended Calls : 1 call per minute for the fixtures in progress otherwise 1 call per day.
推荐调用次数：对于正在进行的赛事，每分钟1次调用；否则，每天1次调用。

You can also retrieve all the events of the fixtures in progress with to the endpoint fixtures?live=all
你也可以通过端点fixtures?live=all检索所有进行中的赛事的事件。

Here is an example of what can be achieved
以下是可以实现的示例

demo-events

query Parameters 查询参数
fixture 赛事
required 必填
integer 整数
The id of the fixture 赛事的ID

team 球队	
integer 整数
The id of the team 球队的标识

player 球员	
integer 整数
The id of the player 球员的ID

type 类型	
string 字符串
The type 类型

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/fixtures/events

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/fixtures/events?fixture=215662", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "fixtures/events",
"parameters": {
"fixture": "215662"
},
"errors": [ ],
"results": 18,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{}
]
}
Lineups 阵容
Get the lineups for a fixture. 获取一场比赛的阵容。

Lineups are available between 20 and 40 minutes before the fixture when the competition covers this feature. You can check this with the endpoint leagues and the coverage field.
当赛事包含此功能时，阵容会在比赛开始前20至40分钟公布。您可以通过端点leagues和coverage字段进行查询。

It's possible that for some competitions the lineups are not available before the fixture, in this case, they are updated and available after the match with a variable delay depending on the competition.
对于某些比赛，可能在赛事开始前无法获取阵容，在这种情况下，阵容会在赛后更新并公布，但不同比赛的更新延迟时间有所不同。

Available datas 可用数据

Formation 阵型
Coach 教练
Start XI 首发阵容
Substitutes 替补队员
Players' positions on the grid * 球员在网格上的位置 *

X = row and Y = column (X:Y) X = 行，Y = 列（X:Y）

Line 1 X being the one of the goal and then for each line this number is incremented. The column Y will go from left to right, and incremented for each player of the line.
第1行的X是目标之一，然后每行的这个数字都会递增。Y列将从左到右排列，并且每行的每个玩家对应的值都会递增。

* As a new feature, some irregularities may occur, do not hesitate to report them on our public Roadmap

Update Frequency : This endpoint is updated every 15 minutes.
更新频率：此端点每15分钟更新一次。

Recommended Calls : 1 call every 15 minutes for the fixtures in progress otherwise 1 call per day.
推荐调用次数：对于进行中的赛事，每15分钟调用1次，否则每天调用1次。

Here are several examples of what can be done
以下是一些可以实现的示例

demo-lineups

demo-lineups

query Parameters 查询参数
fixture 赛事
required 必填
integer 整数
The id of the fixture 赛事的ID

team 球队	
integer 整数
The id of the team 球队的标识

player 球员	
integer 整数
The id of the player 球员的ID

type 类型	
string 字符串
The type 类型

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/fixtures/lineups

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/fixtures/lineups?fixture=592872", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "fixtures/lineups",
"parameters": {
"fixture": "592872"
},
"errors": [ ],
"results": 2,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{}
]
}
Players statistics 球员统计数据
Get the players statistics from one fixture.
获取一场比赛中球员的统计数据。

Update Frequency : This endpoint is updated every minute.
更新频率：此端点每分钟更新一次。

Recommended Calls : 1 call every minute for the fixtures in progress otherwise 1 call per day.
推荐调用次数：对于进行中的赛事，建议每分钟调用1次；否则，建议每天调用1次。

query Parameters 查询参数
fixture 赛事
required 必填
integer 整数
The id of the fixture 赛事的ID

team 球队	
integer 整数
The id of the team 球队的标识

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/fixtures/players

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/fixtures/players?fixture=169080", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "fixtures/players",
"parameters": {
"fixture": "169080"
},
"errors": [ ],
"results": 2,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Injuries 伤害
Injuries 伤病情况
Get the list of players not participating in the fixtures for various reasons such as suspended, injured for example.
获取因各种原因（例如停赛、受伤）不参加比赛的球员名单。

Being a new endpoint, the data is only available from April 2021.
作为一个新的端点，其数据仅从2021年4月开始可用。

There are two types: 有两种类型：

Missing Fixture : The player will not play the fixture.
Missing Fixture：该球员将不会参加这场比赛。
Questionable : The information is not yet 100% sure, the player may eventually play the fixture.
Questionable：该信息尚未100%确定，这名球员最终可能会参加这场比赛。
Examples available in Request samples "Use Cases".
请求示例中的“用例”部分提供了示例。

All the parameters of this endpoint can be used together.
该端点的所有参数都可以一起使用。

This endpoint requires at least one parameter.
此端点至少需要一个参数。

Update Frequency : This endpoint is updated every 4 hours.
更新频率：此端点每4小时更新一次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
league 联赛	
integer 整数
The id of the league 联赛的标识

season 赛季	
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league, required with league, team and player parameters
联赛的赛季，需要联赛、球队和球员参数

fixture 赛事	
integer 整数
The id of the fixture 赛事的ID

team 球队	
integer 整数
The id of the team 球队的标识

player 球员	
integer 整数
The id of the player 球员的ID

date 日期	
stringYYYY-MM-DD 字符串YYYY-MM-DD
A valid date 有效的日期

ids 标识	
stringMaximum of 20 fixtures ids 字符串最多20个赛事ID
Value: "id-id-id" 值："id-id-id
One or more fixture ids 一个或多个赛事 ID

timezone 时区	
string 字符串
A valid timezone from the endpoint Timezone
来自端点Timezone的有效时区

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/injuries /伤病

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/injuries?fixture=686314", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "injuries",
"parameters": {
"fixture": "686314"
},
"errors": [ ],
"results": 13,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{}
]
}
Predictions 预测
Predictions 预测
Get predictions about a fixture. 获取关于一场比赛的预测。

The predictions are made using several algorithms including the poisson distribution, comparison of team statistics, last matches, players etc…
这些预测是通过多种算法做出的，包括泊松分布、球队统计数据对比、最近的比赛、球员等……

Bookmakers odds are not used to make these predictions
这些预测并非利用博彩公司的赔率做出的。

Also provides some comparative statistics between teams
还提供一些球队之间的比较统计数据

Available Predictions 可用预测

Match winner : Id of the team that can potentially win the fixture
比赛获胜者：可能赢得这场比赛的球队的ID
Win or Draw : If True indicates that the designated team can win or draw
胜或平：如果True，表示指定球队可能获胜或打平
Under / Over : -1.5 / -2.5 / -3.5 / -4.5 / +1.5 / +2.5 / +3.5 / +4.5 *
低于/高于：-1.5 / -2.5 / -3.5 / -4.5 / +1.5 / +2.5 / +3.5 / +4.5 *
Goals Home : -1.5 / -2.5 / -3.5 / -4.5 *
主场进球数：-1.5 / -2.5 / -3.5 / -4.5 *
Goals Away -1.5 / -2.5 / -3.5 / -4.5 *
客队进球数 -1.5 / -2.5 / -3.5 / -4.5 *
Advice (Ex : Deportivo Santani or draws and -3.5 goals)
建议 （例如：桑坦尼竞技队或平局以及-3.5个进球）
* -1.5 means that there will be a maximum of 1.5 goals in the fixture, i.e : 1 goal
* -1.5 表示这场比赛最多会有 1.5 个进球，即：1 个进球

Update Frequency : This endpoint is updated every hour.
更新频率：此端点每小时更新一次。

Recommended Calls : 1 call per hour for the fixtures in progress otherwise 1 call per day.
推荐调用次数：对于进行中的赛事，每小时调用1次，否则每天调用1次。

Here is an example of what can be achieved
以下是可以实现的示例

demo-prediction

query Parameters 查询参数
fixture 赛事
required 必填
integer 整数
The id of the fixture 赛事的ID

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/predictions /预测

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/predictions?fixture=198772", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "predictions",
"parameters": {
"fixture": "198772"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Coachs 教练
Coachs 教练们
Get all the information about the coachs and their careers.
获取所有关于教练及其职业生涯的信息。

To get the photo of a coach you have to call the following url: https://media.api-sports.io/football/coachs/{coach_id}.png
要获取教练的照片，你需要调用以下网址：https://media.api-sports.io/football/coachs/{coach_id}.png

Update Frequency : This endpoint is updated every day.
更新频率：此端点每天更新。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
id 标识	
integer 整数
The id of the coach 教练的ID

team 球队	
integer 整数
The id of the team 球队的标识

search 搜索	
string >= 3 characters 字符串 >= 3 个字符
The name of the coach 教练的名字

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/coachs /教练们

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/coachs?team=85", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "coachs",
"parameters": {
"team": "85"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Players 球员
Seasons 赛季
Get all available seasons for players statistics.
获取所有可用于球员统计的赛季。

Update Frequency : This endpoint is updated every day.
更新频率：此端点每天更新。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
player 球员	
integer 整数
The id of the player 球员的ID

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/players/seasons /球员/赛季

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/players/seasons", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "players/seasons",
"parameters": [ ],
"errors": [ ],
"results": 35,
"paging": {
"current": 1,
"total": 1
},
"response": [
1966,
1982,
1986,
1990,
1991,
1992,
1993,
1994,
1995,
1996,
1997,
1998,
1999,
2000,
2001,
2002,
2003,
2004,
2005,
2006,
2007,
2008,
2009,
2010,
2011,
2012,
2013,
2014,
2015,
2016,
2017,
2018,
2019,
2020,
2022
]
}
Profiles 简介
Returns the list of all available players.
返回所有可用玩家的列表。

It is possible to call this endpoint without parameters, but you will need to use the pagination to get all available players.
可以不带参数调用此端点，但你需要使用分页来获取所有可用的玩家。

To get the photo of a player you have to call the following url: https://media.api-sports.io/football/players/{player_id}.png
要获取球员的照片，你需要调用以下网址：https://media.api-sports.io/football/players/{player_id}.png

This endpoint uses a pagination system, you can navigate between the different pages with to the page parameter.
此端点使用分页系统，您可以通过page参数在不同页面之间导航。

Pagination : 250 results per page.
分页：每页250条结果。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per week.
推荐调用次数：每周1次。

query Parameters 查询参数
player 球员	
integer 整数
The id of the player 球员的ID

search 搜索	
string >= 3 characters 字符串 >= 3 个字符
The lastname of the player 球员的姓氏

page 页	
integer 整数
Default: 1 默认值：1
Use for the pagination 用于分页

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/players/profiles

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/players/profiles?player=276", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "players/profiles",
"parameters": {
"player": "276"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Statistics 统计数据
Get players statistics. 获取球员统计数据。

This endpoint returns the players for whom the profile and statistics data are available. Note that it is possible that a player has statistics for 2 teams in the same season in case of transfers.
此端点返回可获取profile和statistics的球员。请注意，在球员转会的情况下，同一赛季中一名球员可能会有两支球队的统计数据。

The statistics are calculated according to the team id, league id and season.
统计数据是根据球队id、联赛id和season计算的。

You can find the available seasons by using the endpoint players/seasons.
你可以通过端点 players/seasons 找到可用的 seasons。

To get the squads of the teams it is better to use the endpoint players/squads.
要获取球队的阵容，最好使用端点players/squads。

The players id are unique in the API and players keep it among all the teams they have been in.
球员的id在API中是唯一的，并且球员在其效力过的所有球队中都保持这一id不变。

In this endpoint you have the rating field, which is the rating of the player according to a match or a season. This data is calculated according to the performance of the player in relation to the other players of the game or the season who occupy the same position (Attacker, defender, goal...). There are different algorithms that take into account the position of the player and assign points according to his performance.
在这个端点中，您会看到rating字段，它是根据一场比赛或一个赛季得出的球员评分。该数据是根据球员的表现，并与同场比赛或同赛季中占据相同位置的其他球员进行比较后计算得出的（前锋、后卫、守门员……）。有多种算法会考虑球员的位置，并根据其表现分配分数。

To get the photo of a player you have to call the following url: https://media.api-sports.io/football/players/{player_id}.png
要获取球员的照片，你需要调用以下网址：https://media.api-sports.io/football/players/{player_id}.png

This endpoint uses a pagination system, you can navigate between the different pages with to the page parameter.
此端点使用分页系统，您可以通过page参数在不同页面之间导航。

Pagination : 20 results per page. 分页：每页20条结果。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

Tutorials : 教程：

HOW TO GET ALL TEAMS AND PLAYERS FROM A LEAGUE ID
如何从联赛ID获取所有球队和球员
query Parameters 查询参数
id 标识	
integer 整数
The id of the player 球员的ID

team 球队	
integer 整数
The id of the team 球队的标识

league 联赛	
integer 整数
The id of the league 联赛的标识

season 赛季	
integer = 4 characters YYYY | Requires the fields Id, League or Team...
整数 = 4个字符 YYYY | 需要字段Id、League或Team...
The season of the league 联赛赛季

search 搜索	
string >= 4 characters Requires the fields League or Team
字符串 >= 4 个字符 需包含联赛或球队字段
The name of the player 球员的名字

page 页	
integer 整数
Default: 1 默认值：1
Use for the pagination 用于分页

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/players /球员

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/players?id=276&season=2019", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "players",
"parameters": {
"id": "276",
"season": "2019"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Squads 球队阵容
Return the current squad of a team when the team parameter is used. When the player parameter is used the endpoint returns the set of teams associated with the player.
当使用team参数时，返回球队当前的阵容。当使用player参数时，该端点返回与该球员相关联的球队集合。

The response format is the same regardless of the parameter sent.
无论发送的参数如何，响应格式都是相同的。

This endpoint requires at least one parameter.
此端点至少需要一个参数。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per week.
推荐调用次数：每周1次。

query Parameters 查询参数
team 球队	
integer 整数
The id of the team 球队的标识

player 球员	
integer 整数
The id of the player 球员的ID

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/players/squads /球员/阵容

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/players/squads?team=33", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "players/squads",
"parameters": {
"team": "33"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Teams 球队
Returns the list of teams and seasons in which the player played during his career.
返回该球员职业生涯中效力过的球队和赛季列表。

This endpoint requires at least one parameter.
此端点至少需要一个参数。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per week.
推荐调用次数：每周1次。

query Parameters 查询参数
player 球员
required 必填
integer 整数
The id of the player 球员的ID

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/players/teams /球员/球队

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/players/teams?player=276", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "players/teams",
"parameters": {
"player": "276"
},
"errors": [ ],
"results": 8,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{},
{}
]
}
Top Scorers 最佳射手
Get the 20 best players for a league or cup.
获取一个联赛或杯赛的20名最佳球员。

How it is calculated: 其计算方式：

1 : The player that has scored the higher number of goals
1：进球数更多的球员
2 : The player that has scored the fewer number of penalties
2：罚进点球数量较少的球员
3 : The player that has delivered the higher number of goal assists
3：提供更多助攻的球员
4 : The player that scored their goals in the higher number of matches
4：在更多比赛中进球的球员
5 : The player that played the fewer minutes
5：出场时间更少的球员
6 : The player that plays for the team placed higher on the table
6：为排名更高的球队效力的球员
7 : The player that received the fewer number of red cards
7：获得红牌数量较少的球员
8 : The player that received the fewer number of yellow cards
8：获得黄牌数量较少的球员
Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
league 联赛
required 必填
integer 整数
The id of the league 联赛的标识

season 赛季
required 必填
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/players/topscorers

Request samples 请求示例
PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/players/topscorers?season=2018&league=61", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "players/topscorers",
"parameters": {
"league": "61",
"season": "2018"
},
"errors": [ ],
"results": 20,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{}
]
}
Top Assists 顶级助攻
Get the 20 best players assists for a league or cup.
获取某联赛或杯赛中助攻表现最佳的20名球员。

How it is calculated: 其计算方式：

1 : The player that has delivered the higher number of goal assists
1：助攻次数更多的球员
2 : The player that has scored the higher number of goals
2：进球数更多的球员
3 : The player that has scored the fewer number of penalties
3：罚点球次数较少的球员
4 : The player that assists in the higher number of matches
4：在更多比赛中提供助攻的球员
5 : The player that played the fewer minutes
5：出场时间更少的球员
6 : The player that received the fewer number of red cards
6：获得红牌数量较少的球员
7 : The player that received the fewer number of yellow cards
7：获得黄牌数量更少的球员
Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
league 联赛
required 必填
integer 整数
The id of the league 联赛的标识

season 赛季
required 必填
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/players/topassists

Request samples 请求示例
PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/players/topassists?season=2020&league=61", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "players/topassists",
"parameters": {
"season": "2020",
"league": "61"
},
"errors": [ ],
"results": 20,
"paging": {
"current": 0,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{}
]
}
Top Yellow Cards 顶级黄牌
Get the 20 players with the most yellow cards for a league or cup.
获取联赛或杯赛中获得黄牌最多的20名球员。

How it is calculated: 其计算方式：

1 : The player that received the higher number of yellow cards
1：获得更多黄牌的球员
2 : The player that received the higher number of red cards
2：获得更多红牌的球员
3 : The player that assists in the higher number of matches
3：助攻场次更多的球员
4 : The player that played the fewer minutes
4：出场时间更少的球员
Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
league 联赛
required 必填
integer 整数
The id of the league 联赛的标识

season 赛季
required 必填
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/players/topyellowcards /players/顶级黄牌

Request samples 请求示例
PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/players/topyellowcards?season=2020&league=61", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "players/topyellowcards",
"parameters": {
"season": "2020",
"league": "61"
},
"errors": [ ],
"results": 20,
"paging": {
"current": 0,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{}
]
}
Top Red Cards 红牌榜榜首
Get the 20 players with the most red cards for a league or cup.
获取在某一联赛或杯赛中红牌数量最多的20名球员。

How it is calculated: 其计算方式：

1 : The player that received the higher number of red cards
1：获得红牌数量较多的球员
2 : The player that received the higher number of yellow cards
2：获得更多黄牌的球员
3 : The player that assists in the higher number of matches
3：助攻场次更多的球员
4 : The player that played the fewer minutes
4：出场时间更少的球员
Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
league 联赛
required 必填
integer 整数
The id of the league 联赛的标识

season 赛季
required 必填
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/players/topredcards

Request samples 请求示例
PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/players/topredcards?season=2020&league=61", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "players/topredcards",
"parameters": {
"season": "2020",
"league": "61"
},
"errors": [ ],
"results": 20,
"paging": {
"current": 0,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{}
]
}
Transfers 转会
Transfers 转会
Get all available transfers for players and teams
获取球员和球队的所有可用转会信息

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
player 球员	
integer 整数
The id of the player 球员的ID

team 球队	
integer 整数
The id of the team 球队的标识

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/transfers /转会

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/transfers?player=35845", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "transfers",
"parameters": {
"player": "35845"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Trophies 奖杯
Trophies 奖杯
Get all available trophies for a player or a coach.
获取一名球员或教练的所有可用奖杯。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
player 球员	
integer 整数
The id of the player 球员的ID

players 球员	
stringMaximum of 20 players ids 字符串最多20个球员ID
Value: "id-id-id" 值："id-id-id
One or more players ids 一个或多个球员的标识

coach 教练	
integer 整数
The id of the coach 教练的ID

coachs 教练们	
stringMaximum of 20 coachs ids 字符串最多20个教练ID
Value: "id-id-id" 值："id-id-id
One or more coachs ids 一个或多个教练的ID

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/trophies /奖杯

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/trophies?player=276", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json
Example 示例

Default
Default 默认

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "trophies",
"parameters": {
"player": "276"
},
"errors": [ ],
"results": 38,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{},
{},
{},
{}
]
}
Sidelined 缺阵
Sidelined 缺阵
Get all available sidelined for a player or a coach.
获取球员或教练的所有可用缺席信息。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
player 球员	
integer 整数
The id of the player 球员的ID

players 球员	
stringMaximum of 20 players ids 字符串最多20个球员ID
Value: "id-id-id" 值："id-id-id
One or more players ids 一个或多个球员的标识

coach 教练	
integer 整数
The id of the coach 教练的ID

coachs 教练们	
stringMaximum of 20 coachs ids 字符串最多20个教练ID
Value: "id-id-id" 值："id-id-id
One or more coachs ids 一个或多个教练的ID

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/sidelined /缺阵

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/sidelined?player=276", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json
Example 示例

Default
Default 默认

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "sidelined",
"parameters": {
"player": "276"
},
"errors": [ ],
"results": 27,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{}
]
}
Odds (In-Play) 赔率（实时）
odds/live 赔率/实时
This endpoint returns in-play odds for fixtures in progress.
此端点返回进行中赛事的实时赔率。

Fixtures are added between 15 and 5 minutes before the start of the fixture. Once the fixture is over they are removed from the endpoint between 5 and 20 minutes. No history is stored. So fixtures that are about to start, fixtures in progress and fixtures that have just ended are available in this endpoint.
赛事将在开始前15至5分钟添加到端点中。赛事结束后，它们会在5至20分钟内从端点中移除。不存储任何历史记录。因此，即将开始的赛事、进行中的赛事以及刚刚结束的赛事都可在该端点中获取。

Update Frequency : This endpoint is updated every 5 seconds.*
更新频率：此端点每5秒更新一次。*

* This value can change in the range of 5 to 60 seconds

INFORMATIONS ABOUT STATUS 关于状态的信息

"status": {
    "stopped": false, // True if the fixture is stopped by the referee for X reason
    "blocked": false, // True if bets on this fixture are temporarily blocked
    "finished": false // True if the fixture has not started or if it is finished
},
INFORMATIONS ABOUT VALUES 关于值的信息

When several identical values exist for the same bet the main field is set to True for the bet being considered, the others will have the value False.
当同一投注存在多个相同的值时，对于正在考虑的投注，main字段会被设为True，其他投注的该字段值则为False。

The main field will be set to True only if several identical values exist for the same bet.
只有当同一投注存在多个相同的值时，main字段才会被设为True。

When a value is unique for a bet the main value will always be False or null.
当一个值对于某个投注而言是唯一的时，main值将始终为False或null。

Example below : 以下示例：

"id": 36,
"name": "Over/Under Line",
"values": [
    {
        "value": "Over",
        "odd": "1.975",
        "handicap": "2",
        "main": true, // Bet to consider
        "suspended": false // True if this bet is temporarily suspended
    },
    {
        "value": "Over",
        "odd": "3.45",
        "handicap": "2",
        "main": false, // Bet to no consider
        "suspended": false
    },
]
query Parameters 查询参数
fixture 赛事	
integer 整数
The id of the fixture 赛事的ID

league 联赛	
integer 整数 (In this endpoint the "season" parameter is ...
（在此端点中，“season”参数是……
Show pattern 显示模式
The id of the league 联赛的标识

bet 赌注	
integer 整数
The id of the bet 赌注的标识

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/odds/live /odds/实时

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/odds/live?bet=1&league=39", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "odds/live",
"parameters": {
"fixture": "721238"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
odds/live/bets 赔率/实时/投注
Get all available bets for in-play odds.
获取所有可用的实时赔率投注。

All bets id can be used in endpoint odds/live as filters, but are not compatible with endpoint odds for pre-match odds.
所有投注id都可用作端点odds/live中的筛选条件，但与用于赛前赔率的端点odds不兼容。

Update Frequency : This endpoint is updated every 60 seconds.
更新频率：此端点每60秒更新一次。

query Parameters 查询参数
id 标识	
string 字符串
The id of the bet name 投注名称的标识

search 搜索	
string = 3 characters 字符串 = 3 个字符
The name of the bet 赌注名称

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/odds/live/bets /赔率/实时/投注

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/odds/bets", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "odds/live/bets",
"parameters": [ ],
"errors": [ ],
"results": 137,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{}
]
}
Odds (Pre-Match) 赔率（赛前）
Odds 赔率
Get odds from fixtures, leagues or date.
从赛事、联赛或日期获取赔率。

This endpoint uses a pagination system, you can navigate between the different pages with to the page parameter.
此端点使用分页系统，您可以通过page参数在不同页面之间导航。

Pagination : 10 results per page. 分页：每页10条结果。

We provide pre-match odds between 1 and 14 days before the fixture.
我们提供赛事开始前1至14天的赛前赔率。

We keep a 7-days history (The availability of odds may vary according to the leagues, seasons, fixtures and bookmakers)
我们保留7天的历史记录（赔率的可用性可能因联赛、赛季、赛程和博彩公司而异）

Update Frequency : This endpoint is updated every 3 hours.
更新频率：此端点每3小时更新一次。

Recommended Calls : 1 call every 3 hours.
推荐调用次数：每3小时1次。

query Parameters 查询参数
fixture 赛事	
integer 整数
The id of the fixture 赛事的ID

league 联赛	
integer 整数
The id of the league 联赛的标识

season 赛季	
integer = 4 characters YYYY 整数 = 4个字符的年份（YYYY格式）
The season of the league 联赛赛季

date 日期	
stringYYYY-MM-DD 字符串YYYY-MM-DD
A valid date 有效的日期

timezone 时区	
string 字符串
A valid timezone from the endpoint Timezone
来自端点Timezone的有效时区

page 页	
integer 整数
Default: 1 默认值：1
Use for the pagination 用于分页

bookmaker 博彩公司	
integer 整数
The id of the bookmaker 博彩公司的ID

bet 赌注	
integer 整数
The id of the bet 赌注的标识

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/odds /赔率

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/odds?season=2019&bet=1&bookmaker=6&fixture=157140&league=39", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "odds",
"parameters": {
"fixture": "326090",
"bookmaker": "6"
},
"errors": [ ],
"results": 1,
"paging": {
"current": 1,
"total": 1
},
"response": [
{}
]
}
Mapping 映射
Get the list of available fixtures id for the endpoint odds.
获取赔率端点的可用赛事id列表。

All fixtures, leagues id and date can be used in endpoint odds as filters.
所有赛事、联赛id和date都可以在赔率端点中用作筛选条件。

This endpoint uses a pagination system, you can navigate between the different pages with to the page parameter.
此端点使用分页系统，您可以通过page参数在不同页面之间导航。

Pagination : 100 results per page.
分页：每页100条结果。

Update Frequency : This endpoint is updated every day.
更新频率：此端点每天更新。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
page 页	
integer 整数
Default: 1 默认值：1
Use for the pagination 用于分页

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/odds/mapping /赔率/映射

Request samples 请求示例
PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy 复制
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/odds/mapping", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "odds/mapping",
"parameters": [ ],
"errors": [ ],
"results": 129,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{},
{},
{}
]
}
Bookmakers 博彩公司
Get all available bookmakers. 获取所有可用的博彩公司。

All bookmakers id can be used in endpoint odds as filters.
所有博彩公司的id都可用作赔率端点中的筛选条件。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
id 标识	
integer 整数
The id of the bookmaker 博彩公司的ID

search 搜索	
string = 3 characters 字符串 = 3 个字符
The name of the bookmaker 博彩公司的名称

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out 499 超时
500 Internal Server Error 500 内部服务器错误

get 获取
/odds/bookmakers /赔率/博彩公司

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy 复制
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/odds/bookmakers", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "odds/bookmakers",
"parameters": [ ],
"errors": [ ],
"results": 15,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{},
{}
]
}
Bets 投注 获取赛前赔率的所有可用投注。 所有投注的id都可用作赔率端点中的筛选条件，但与用于实时赔率的odds/live端点不兼容。 更新频率：此端点每周更新数次。 建议调用次数：每天1次。 查询参数 id 字符串 投注名称的标识
Get all available bets for pre-match odds.
获取赛前赔率的所有可用投注。

All bets id can be used in endpoint odds as filters, but are not compatible with endpoint odds/live for in-play odds.
所有投注id都可在赔率端点中用作筛选条件，但与用于实时赔率的odds/live端点不兼容。

Update Frequency : This endpoint is updated several times a week.
更新频率：此端点每周更新数次。

Recommended Calls : 1 call per day.
推荐调用次数：每天1次。

query Parameters 查询参数
id 标识	
string 字符串
The id of the bet name 投注名称的标识

search 搜索	
string = 3 characters 字符串 = 3 个字符
The name of the bet 赌注名称

header Parameters 请求头参数
x-apisports-key x-apisports-密钥
required 必填
string 字符串
Your Api-Key 你的Api密钥

Responses 响应
200 OK 200 成功
204 No Content 204 无内容
499 Time Out
500 Internal Server Error 500 内部服务器错误

get 获取
/odds/bets /赔率/投注

Request samples 请求示例
Use Cases 用例PhpPythonNode 节点JavaScriptCurlRuby 鲁比

Copy 复制
import http.client

conn = http.client.HTTPSConnection("v3.football.api-sports.io")

headers = {
    'x-apisports-key': "XxXxXxXxXxXxXxXxXxXxXxXx"
    }

conn.request("GET", "/odds/bets", headers=headers)

res = conn.getresponse()
data = res.read()

print(data.decode("utf-8"))
Response samples 响应示例
200
204
499
500
Content type 内容类型
application/json

Copy 复制
Expand all 全部展开Collapse all 全部折叠
{
"get": "odds/bets",
"parameters": {
"search": "under"
},
"errors": [ ],
"results": 7,
"paging": {
"current": 1,
"total": 1
},
"response": [
{},
{},
{},
{},
{},
{},
{}
]
}
