# Jeollado-IP-Check
이 모듈은 특정 IP가 전라도 지역에 할당된 IP인지를 검사하는 Python 모듈입니다.
## 설치
1. pip install geoip2로 GeoIP2 라이브러리를 받으세요.
2. jeollado_ip_check.py 파일을 다운로드 받아 Lib 폴더에 넣으세요.
## 사용법
이 모듈에는 다음 2가지 함수, 1가지의 상수가 존재합니다.
### load()
이 함수는 다음 인수 1개를 받습니다.
* location: GeoIP City 데이터베이스 파일의 주소를 입력합니다.
GeoIP City 데이터베이스를 로드합니다. 사용 전 반드시 호출해야 합니다.
이 함수는 아무 값도 반환하지 않습니다.
### check()
이 함수는 다음 인수 1개를 받습니다.
* ip : 전라도 IP 여부를 확인할 IP입니다.
이 함수는 ip 인수의 IP가 전라도 IP일 경우 True를, 전라도 IP가 아닐 경우 False를 반환합니다.
### JEOLLADO
이 상수는 전라도에 해당하는 지역 ISO 코드 값을 저장하는 집합입니다.
값 : {"29", "45", "46"}