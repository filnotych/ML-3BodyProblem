import torch


def train_epoch(model, dataloader, criterion, optimizer):

    model.train()
    total_loss = 0

    for X, y in dataloader:

        optimizer.zero_grad()

        logits = model(X)

        loss = criterion(logits, y)

        loss.backward()

        optimizer.step()

        total_loss += loss.item() * X.size(0)

    return total_loss / len(dataloader.dataset)

def validate_epoch(model, dataloader, criterion):

    model.eval()

    total_loss = 0
    correct = 0

    with torch.no_grad():

        for X, y in dataloader:

            logits = model(X)

            loss = criterion(logits, y)

            predictions = logits.argmax(dim=1)

            correct += (predictions == y).sum().item()

            total_loss += loss.item() * X.size(0)

    average_loss = total_loss / len(dataloader.dataset)
    accuracy = correct / len(dataloader.dataset)

    return average_loss, accuracy