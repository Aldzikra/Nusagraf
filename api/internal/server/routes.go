package server

import (
	"github.com/aldzikra/nusagraf/internal/features/celah"
	"github.com/aldzikra/nusagraf/internal/features/paper"
	"github.com/aldzikra/nusagraf/internal/features/peta"
	"github.com/aldzikra/nusagraf/internal/features/search"
	"github.com/aldzikra/nusagraf/internal/features/tanya"
	"github.com/gin-gonic/gin"
)

type RoutesHandler struct {
	Search *search.Handler
	Paper  *paper.Handler
	Tanya  *tanya.Handler
	Celah  *celah.Handler
	Peta   *peta.Handler
}

func RegisterRoutes(api *gin.RouterGroup, h *RoutesHandler) {
	api.GET("/search", h.Search.Search)
	api.GET("/papers/:id", h.Paper.FindByID)
	api.POST("/tanya", h.Tanya.Ask)
	api.GET("/peta", h.Peta.GetGraph)
	api.GET("/celah", h.Celah.FindGap)
}
