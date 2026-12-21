# 🎵 개인 음악 라이브러리 관리 시스템

좋아하는 음악 정보를 직접 등록하고 관리할 수 있는 **Django 웹 프로그램**입니다.
혼자 5일 동안 테이블 설계부터 화면까지 만들었습니다.

| 구분 | 내용 |
|---|---|
| 기간 | 2026.09.21 ~ 2026.09.29 (개인, 작업일 5일) |
| 스택 | Python, Django, HTML5, MySQL, MySQL Workbench, VS Code |
| 상세 문서 | [Notion 포트폴리오](https://app.notion.com/p/AI-43162e1e388e802e9b10e3d5039b22c1) |

## ✨ 기능

- 음악 목록 조회 및 제목 / 아티스트 / 앨범 / 메모 검색
- 장르 필터
- 음악 등록(create), 상세보기(read), 수정(update), 삭제(delete, 확인 창)
- 별점과 발매년도 입력값 검증
- 초기 음악 5곡 자동 등록
- Django 관리자(`/admin/`) 지원

## 🗂 데이터베이스 설계

음악 테이블 10개 컬럼을 직접 정의했습니다. (번호(기본키), 곡 제목, 가수, 앨범, 장르, 발매 연도, 별점(0~5점, 기본값 0), 메모, 등록일, 수정일)

## 📸 화면

### 메인 화면 (home)
![home](docs/images/01-home.png)

### 음악 정보 추가 (create)
![create](docs/images/02-create.png)

### 상세 정보 조회 (read)
![read](docs/images/03-read.png)

### 음악 정보 수정 (update)
![update](docs/images/04-update.png)

### 삭제 확인 창 (delete)
![delete](docs/images/05-delete.png)

## 🚀 실행 방법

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

## 💭 프로젝트 소감

초반에 만든 CRUD 중심 프로젝트라 화면이랑 DB를 연결해 보는 데 집중했습니다. 직접 해 보면서 Django 코드가 어떤 순서로 흘러가는지 감을 잡을 수 있었고, 화면에서 입력한 값이 DB에 들어가고 다시 화면에 나오는 흐름을 알게 됐습니다. 혼자 처음부터 끝까지 만들어 보면서 기초의 중요성을 느꼈고, 기본기를 꾸준히 다져야겠다고 생각했습니다.
