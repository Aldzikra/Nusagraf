package workspace

import "time"

type PrepareReq struct {
	ID    string `json:"id"`
	Topic string `json:"topic"`
}

type ProgressRes struct {
	Status    string `json:"status"`
	Papers    int    `json:"papers"`
	Extracted int    `json:"extracted"`
}

type CreateReq struct {
	Topic string `json:"topic" binding:"required"`
}

type WorkspaceRes struct {
	ID        string    `json:"id"`
	Topic     string    `json:"topic"`
	CreatedAt time.Time `json:"created_at"`
}
