from fastapi import APIRouter, status, Depends, HTTPException, BackgroundTasks
from app.models import Book, Order, createOrder, getOrder, updateOrder
from sqlmodel import Session, select
from app.database import get_session
from app.logger import logger
from app.auth.dependencies import get_current_user

router = APIRouter(
    prefix="/orders",
    tags = ["Orders"]
)

def write_log(message : str):

    with open("order_summary.txt", "a") as file:

        file.write(message)

@router.post("/", response_model=getOrder, status_code=status.HTTP_201_CREATED)
def create_order(order : createOrder, 
                background_task : BackgroundTasks, 
                session : Session = Depends(get_session),
                current_user : str = Depends(get_current_user)
                ):

    try:
        book = session.exec(select(Book).where(Book.name == order.book_name)).first()

        if not book:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="The book is currently not available"
            )

        new_order = Order(
            user_name = current_user,
            book_name = order.book_name,
            price = book.price
        )

        session.add(new_order)
        session.commit()
        session.refresh(new_order)

        logger.info(f"Order is submitted successfully, Named: {current_user} - {book.name}")

        background_task.add_task(write_log, f"New order is submitted successfully! Named: {current_user} - {book.name} \n")

        return new_order
    
    except HTTPException:

        raise

    except Exception as e:

        logger.error(f"There is some error in taking order. Error : {e}")

        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="There is some internal error in creating order"
        )


@router.get("/",  response_model=list[getOrder], status_code=status.HTTP_200_OK)
def get_orders(session : Session = Depends(get_session), current_user : str = Depends(get_current_user)):

    try:

        item = select(Order).where(Order.user_name == current_user)
        orders = session.exec(item).all()

        if not orders:

            logger.warning("Currently order are unavailable!")

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Orders are not available."
            )
        
        logger.info(f"All orders are fetched successfully")

        return orders
    
    except HTTPException:

        raise
    
    except Exception as e:

        logger.error(f"There is some internal in fetching orders : {e}")

        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="There is some internal error in fetching orders"
        )
    
@router.get("/{order_id}",  response_model=getOrder, status_code=status.HTTP_200_OK)
def get_order(order_id : int, 
            session : Session = Depends(get_session),
            current_user : str = Depends(get_current_user)
            ):

    try:

        order = session.get(Order,order_id)

        if not order:

            logger.warning("No such order is present")

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No such order found."
            )
        
        if order.user_name != current_user:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are not authorized to access that book"
            )
        
        logger.info(f"Order fetched successfully, Named: {order.book_name}")

        return order
    
    except HTTPException:

        raise

    except Exception as e:

        logger.error(f"There is some internal in fetching order : {e}")

        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="There is some internal error in fetching order"
        )


@router.put("/{order_id}",  response_model=getOrder, status_code=status.HTTP_200_OK)
def replace_order(order : createOrder, 
                order_id : int, 
                background_task : BackgroundTasks, 
                session : Session = Depends(get_session),
                current_user : str = Depends(get_current_user)
                ):

    try:

        fetch_order = session.get(Order,order_id)

        if not fetch_order:

            logger.warning("No such order is found")

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No such order found."
            )
        
        if fetch_order.user_name != current_user:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You are unauthorised to replace order"
            )
        

        
        input_order = order.model_dump()

        input_order.pop("id", None)

        for  key,val in input_order.items():

            setattr(fetch_order,key,val)
        
        session.add(fetch_order)
        session.commit()
        session.refresh(fetch_order)
        
        logger.info(f"Order replaced successfully, Named: {fetch_order.book_name} - {fetch_order.user_name}")

        background_task.add_task(write_log, f"Order is replaced successfully! Named: {fetch_order.book_name} - {fetch_order.user_name} \n")

        return fetch_order
    
    except HTTPException:

        raise
    
    except Exception as e:

        logger.error(f"There is some internal in replacing order : {e}")

        raise HTTPException(
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="There is some internal error in replacing order"
        )

@router.patch("/{order_id}", response_model=getOrder, status_code=status.HTTP_200_OK)
def update_order(
    order: updateOrder,
    order_id: int,
    background_task: BackgroundTasks,
    session: Session = Depends(get_session),
    current_user : str = Depends(get_current_user)
):

    fetch_order = session.get(Order, order_id)

    if not fetch_order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    if fetch_order.user_name != current_user:

        raise HTTPException (
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are unauthorized to make any change"
        )

    update_data = order.model_dump(exclude_unset=True)

    if update_data.get("book_name"):

        book = session.exec(
            select(Book).where(Book.name == update_data["book_name"])
        ).first()

        if not book:
            raise HTTPException(
                status_code=404,
                detail="Book not available"
            )

        update_data["price"] = book.price

    for key, val in update_data.items():
        setattr(fetch_order, key, val)

    session.add(fetch_order)
    session.commit()
    session.refresh(fetch_order)

    background_task.add_task(
        write_log,
        f"Order updated: {fetch_order.user_name} - {fetch_order.book_name}\n"
    )

    return fetch_order