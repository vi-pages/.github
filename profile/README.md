# vi-pages

개인 열람용 배포 페이지 모음입니다. 프로젝트가 아니라, 정리한 자료를 GitHub Pages로 올려 두고 보는 곳입니다.

## 사이트

<!-- SITES:START -->
| 사이트 | 설명 | 분류 | 최근 갱신 | 레포 |
|---|---|---|---|---|
| [reels-live-notes](https://vi-pages.github.io/reels-live-notes/) | 릴스 라이브 학습 노트 | notes | 2026-12-10 | [보기](https://github.com/vi-pages/reels-live-notes) |
<!-- SITES:END -->

> 목록은 매일 자동으로 갱신됩니다. Pages가 켜진 공개 레포만 나오며, 최근 갱신 순으로 정렬됩니다.

## 규칙

- 주소: `https://vi-pages.github.io/<레포 이름>/`
- 레포 이름: 사이트 경로가 되므로 소문자와 하이픈만 씁니다.
- 설명: 레포의 description이 위 표의 "설명"이 됩니다.
- 분류: 레포의 첫 번째 topic이 위 표의 "분류"가 됩니다. (예: `notes`, `tool`, `report`)
- 배포: `main` 브랜치 루트. Jekyll 처리를 막으려고 `.nojekyll`을 둡니다.

## 새 사이트 올리기

정적 파일이 있는 폴더에서:

```sh
git init -b main && touch .nojekyll && git add -A && git commit -m "Add site"
gh repo create vi-pages/<이름> --public --source . --push --description "<한 줄 설명>"
gh api -X POST repos/vi-pages/<이름>/pages -f "source[branch]=main" -f "source[path]=/"
gh repo edit vi-pages/<이름> --homepage "https://vi-pages.github.io/<이름>/" --add-topic <분류>
```

목록은 다음 자동 갱신 때 반영됩니다. 바로 반영하려면 `.github` 레포의 Actions에서 **Update site list**를 실행합니다.
