package celah

import (
	"errors"
	"net/http"

	"github.com/gin-gonic/gin"
)

type Handler struct {
	uc *Usecase
}

func NewHandler(uc *Usecase) *Handler {
	return &Handler{uc: uc}
}

func (h *Handler) FindGap(c *gin.Context) {
	topic := c.Query("topic")

	res, err := h.uc.FindGap(c.Request.Context(), topic)
	if err != nil {
		if errors.Is(err, ErrInvalidTopic) {
			c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
			return
		}

		if errors.Is(err, ErrTopicNotFound) {
			c.JSON(http.StatusNotFound, gin.H{"error": err.Error()})
			return
		}

		c.JSON(http.StatusInternalServerError, gin.H{"error": "internal server error"})
		return
	}

	c.JSON(http.StatusOK, gin.H{"data": ToGapResponse(res)})
}

func (h *Handler) GapReport(c *gin.Context) {
	workspace := c.Param("id")

	res, err := h.uc.GapReport(c.Request.Context(), workspace)
	if err != nil {
		if errors.Is(err, ErrReportNotReady) {
			c.JSON(http.StatusNotFound, gin.H{"error": err.Error()})
			return
		}

		c.JSON(http.StatusInternalServerError, gin.H{"error": "internal server error"})
		return
	}

	c.JSON(http.StatusOK, gin.H{"data": ToReportResponse(res)})
}
