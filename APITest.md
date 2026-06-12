# Test API

## 手机端接口

### 用户注册

- curl

```bash
curl --location 'http://localhost:8000/v1/mobile/sign_up' \
--header 'Content-Type: application/json' \
--data '{
    "username": "zhangyunlong3", # 必填字段，不可修改
    "password": "123456hash", # 必填字段，可修改（加密传输）
    "nickname": "ZYL" # 非必填字段，可修改，用于显示用户名
}'
```

- response

```json
{
    "message": "success",
    "data": {
        "unique_id": "94650db3ad22518f86b87368f98e9615" # 用户唯一标识（由服务器生成， 请在客户端存储）
    }
}
```

### 用户登录

- curl

```bash
curl --location 'http://localhost:8000/v1/mobile/sign_in' \
--header 'Content-Type: application/json' \
--data '{
    "username": "zhangyunlong3",
    "password": "123456hash"
}'
```

- response

```json
{
    "message": "success",
    "data": {
        "unique_id": "94650db3ad22518f86b87368f98e9615"
    }
}
```

### 修改用户信息

- curl

```bash
curl --location 'http://localhost:8000/v1/mobile/update' \
--header 'Content-Type: application/json' \
--data '{
    "unique_id": "94650db3ad22518f86b87368f98e9615",
    "password": "123456hash",
    "nickname": "showName"
}'
```

- response

```json
{
    "message": "success",
    "data": {
        "unique_id": "94650db3ad22518f86b87368f98e9615"
    }
}
```

### 连接私有云

```bash
ws://localhost:8000/ws?username=showName&mac_addr=94650db3ad22518f86b87368f98e9615
```