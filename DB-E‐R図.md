```mermaid
erDiagram
Player |{--|{ Match : "複数のプレイヤーが複数の試合に参加"
Tournament ||--|{ Match : "1つのトーナメントに1つ以上の試合が存在"
Player ||--||Tournament : "トーナメント優勝者はプレイヤー1人"

  Account {
    string username
    string password
    bool otp_enabled
    string email
    string default_language
  }
  GameSetting {
    string ball_velocity
    string ball_size
    string map
  }
  Player {
    int id PK
    string name "プレイヤー名"
  }
  Tournament {
    int id PK
    string name "トーナメント名"
    date date "トーナメント日程"
    bool is_over
    reference winner FK "トーナメント優勝者"
  }
  Match {
    int id PK
    reference tournament FK
    int round "回戦"
    positive_int match_number "試合番号"
    timestamp timestamp
    reference player1 FK
    reference player2 FK
    positive_int player1_score
    positive_int player2_score
  }
```