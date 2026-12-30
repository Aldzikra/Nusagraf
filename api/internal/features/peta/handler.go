package peta

import (
	"errors"
	"net/http"

	"github.com/gin-gonic/gin"
)

type Handler struct {
	uc Usecase
}

func NewHandler(uc Usecase) *Handler {
	return &Handler{uc: uc}
}

func (h *Handler) GetGraph(c *gin.Context) {
	workspace_id := c.Param("id")

	graph, err := h.uc.GetGraph(c.Request.Context(), workspace_id)
	if err != nil {
		if errors.Is(err, ErrEmptyGraph) {
			c.JSON(http.StatusNotFound, gin.H{"error": "graph not found"})
			return
		}

		c.JSON(http.StatusInternalServerError, gin.H{"error": "internal server error"})
		return
	}

	c.JSON(http.StatusOK, gin.H{"data": ToGraphRes(graph)})
}
