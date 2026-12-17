# 개인 음악 라이브러리

제공된 MySQL 스키마를 기반으로 만든 Django 음악 관리 시스템입니다.
Django는 로컬 MySQL 데이터베이스에 연결됩니다.

## 실행 방법

```powershell
cd music_library
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

브라우저에서 `http://127.0.0.1:8000/`에 접속합니다.

MySQL 연결 정보는 프로젝트 폴더의 `.env`에서 설정합니다.

## 기능

- 음악 목록 조회 및 제목/아티스트/앨범/메모 검색
- 장르 필터
- 음악 등록, 상세보기, 수정, 삭제
- 평점과 발매년도 입력값 검증
- 제공된 SQL의 초기 음악 5곡 자동 등록
- Django 관리자(`http://127.0.0.1:8000/admin/`) 지원
