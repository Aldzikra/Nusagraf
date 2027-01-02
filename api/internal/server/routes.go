package server

import (
	"github.com/aldzikra/nusagraf/internal/features/auth"
	"github.com/aldzikra/nusagraf/internal/features/celah"
	"github.com/aldzikra/nusagraf/internal/features/paper"
	"github.com/aldzikra/nusagraf/internal/features/peta"
	"github.com/aldzikra/nusagraf/internal/features/search"
	"github.com/aldzikra/nusagraf/internal/features/tanya"
	"github.com/aldzikra/nusagraf/internal/features/workspace"
	"github.com/gin-gonic/gin"
)

type RoutesHandler struct {
	Auth      *auth.Handler
	Search    *search.Handler
	Paper     *paper.Handler
	Tanya     *tanya.Handler
	Celah     *celah.Handler
	Peta      *peta.Handler
	Workspace *workspace.Handler
}

func RegisterRoutes(api *gin.RouterGroup, h *RoutesHandler) {
	api.POST("/auth/register", h.Auth.Create)
	api.POST("/auth/login", h.Auth.Login)
	api.GET("/users/:id", h.Auth.FindByID)
	api.GET("/users/email/", h.Auth.FindByEmail)

	api.GET("/search", h.Search.Search)
	api.GET("/papers/:id", h.Paper.FindByID)
	api.POST("/tanya", h.Tanya.Ask)
	api.GET("/celah", h.Celah.FindGap)

	api.POST("/workspaces", h.Workspace.Create)
	api.GET("/workspaces", h.Workspace.List)
	api.GET("/workspaces/:id", h.Workspace.Progress)
	api.POST("/workspaces/:id/retry", h.Workspace.Retry)

	api.GET("/workspaces/:id/celah", h.Celah.GapReport)
	api.GET("/workspaces/:id/peta", h.Peta.GetGraph)
}
