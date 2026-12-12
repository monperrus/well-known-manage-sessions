# Build index.html from index.bs. Needs bikeshed (uvx runs it without installing).
index.html: index.bs
	uvx bikeshed --die-on=warning spec index.bs index.html

.PHONY: clean
clean:
	rm -f index.html
