# test_github

`develop` 브랜치 변경을 검증하고, 담당자 승인 후 GitHub Pages에 배포하는 반자동 CD 예제입니다.

## 동작 흐름

1. `develop` 대상 Pull Request를 만들면 `PR Validation`이 실행됩니다.
2. 검증과 리뷰를 통과한 PR을 `develop`에 병합합니다.
3. `Development Deployment`가 배포 후보를 생성합니다.
4. `github-pages` Environment 승인 후 Pages에 배포합니다.
5. 배포된 주소에 Smoke Test를 실행합니다.

## 최초 GitHub 설정

1. `Settings > Pages > Build and deployment`에서 Source를 `GitHub Actions`로 설정합니다.
2. `Settings > Environments > github-pages`에서 Required reviewers를 지정합니다.
3. `Settings > Branches`에서 `develop` 보호 규칙을 생성합니다.
4. Pull Request와 최소 1명 승인을 요구합니다.
5. 필수 상태 검사로 `PR Validation / Validate site`를 지정합니다.
6. 직접 Push와 규칙 우회를 제한합니다.

Required reviewers를 설정하지 않으면 배포 Job이 승인 대기 없이 실행되므로 2번 설정이 필수입니다.

## 로컬 검증

```bash
python3 scripts/validate_site.py
```

## 롤백

Actions에서 `Development Deployment`를 수동 실행하고 `ref`에 이전 정상 커밋 SHA를 입력합니다. 동일한 승인 절차 후 이전 버전이 다시 배포됩니다.
