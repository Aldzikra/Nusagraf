package server

import (
	"github.com/aldzikra/nusagraf/internal/features/search"
	"github.com/gin-gonic/gin"
)

func RegisterRoutes(rt *gin.Engine, h *search.Handler) {
	api := rt.Group("/api")
	api.GET("/search", h.Search)
}
