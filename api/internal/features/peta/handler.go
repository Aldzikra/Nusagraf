package peta

import (
	"errors"
	"net/http"
	"strconv"

	"github.com/gin-gonic/gin"
)

type Handler struct {
	uc Usecase
}

func NewHandler(uc Usecase) *Handler {
	return &Handler{uc: uc}
}

func (h *Handler) GetGraph(c *gin.Context) {
	limit := 0
	if raw := c.Query("limit"); raw != "" {
		parsed, err := strconv.Atoi(raw)
		if err != nil {
			c.JSON(http.StatusBadRequest, gin.H{"error": "invalid limit"})
			return
		}

		limit = parsed
	}

	graph, err := h.uc.GetGraph(c.Request.Context(), limit)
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
